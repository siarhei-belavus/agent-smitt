#!/usr/bin/env python3
"""Collect delivery-behavior metrics from local Claude Code and Codex transcripts.

Read-only over the history stores. Writes metrics.json and summary.md to --out,
which must lie outside this repository. Prints only aggregate numbers.
See README.md in this directory for definitions and limitations.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import datetime as dt
import fnmatch
import glob
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

SCHEMA_VERSION = 1
REPO_ROOT = Path(__file__).resolve().parents[2]
PACK_ROOT = REPO_ROOT / 'skills'
# Skill names that existed in earlier pack versions and no longer have a directory.
HISTORIC_SKILLS = {'coordinate-delivery'}
SUBDIRS = ('scripts', 'references', 'tests', 'agents')
ACTIVE_GAP_SECONDS = 600
SHORT_MESSAGE_CHARS = 200
ORCHESTRATING_SUBAGENTS = 3
LATER_TEXTS = 10  # user messages after the first that may name the ticket

ROLES = (
    'deliver-ticket-coordinator', 'deliver-spec-coordinator', 'implementer',
    'standards-reviewer', 'spec-reviewer', 'context-assembly', 'validation', 'other',
)
COORDINATORS = ('deliver-ticket-coordinator', 'deliver-spec-coordinator')
REVIEWERS = ('standards-reviewer', 'spec-reviewer')
DELIVERY_ROLES = set(ROLES) - {'other'}

READ_VERBS = {'cat', 'sed', 'head', 'tail', 'nl', 'less', 'more', 'bat', 'awk', 'rg', 'grep', 'Get-Content', 'type'}
TICKET_STOP_PREFIXES = {
    'UTF', 'SHA', 'ISO', 'RFC', 'HTTP', 'HTTPS', 'TLS', 'SSL', 'GPT', 'CVE', 'ADR', 'AES', 'RSA', 'ECMA',
    'ES', 'IEEE', 'PEP', 'CP', 'FIPS', 'GLM', 'TCP', 'UDP', 'IPV', 'WCAG', 'OWASP', 'CWE', 'X',
}

# Role markers in the first brief, Skill arguments, agent name or description. Earliest match wins.
ROLE_TEXT = [
    ('context-assembly', r'context[ _-]?assembl'),
    ('standards-reviewer', r'standards[ _-]?(?:only|(?:re-?)?review)'),
    ('spec-reviewer', r'(?<!deliver-)\bspec[ _-]?(?:only|(?:re-?)?review)|spec/acceptance'),
    ('validation', r'validation agent'),
    ('implementer', r'implementation agent|\bimplementer\b|`implement` skill|\$implement\b|(?<![\w-])/implement\b'
                    r'|implement an approved design|implementing a small fix'),
    ('deliver-ticket-coordinator', r'`deliver-ticket` skill|\$deliver-ticket\b|(?<![\w-])/deliver-ticket\b|ticket coordinator'),
    ('deliver-spec-coordinator', r'`deliver-spec` skill|\$deliver-spec\b|(?<![\w-])/deliver-spec\b'),
]
ROLE_TEXT = [(r, re.compile(p, re.I)) for r, p in ROLE_TEXT]
AGENT_NAME = [
    ('standards-reviewer', re.compile(r'standards', re.I)),
    ('context-assembly', re.compile(r'context|assembl|authority', re.I)),
    ('spec-reviewer', re.compile(r'(^|[_-])spec([_-]|$|\d)|spec_review|review_spec', re.I)),
    ('validation', re.compile(r'valid|native', re.I)),
    ('implementer', re.compile(r'implement|^delivery$|_delivery$|backend$|^ui$', re.I)),
]
# Sessions about the pack itself (its own evals and retrospectives) are not deliveries.
NOT_DELIVERY_TEXT = re.compile(
    r'comprehension test of agent skill instructions|retrospective|\$retro\b|`retro` skill|(?<![\w-])/retro\b', re.I)
COORDINATOR_TEXT_CHARS = 200  # coordinator markers count only at the start of a brief
REVIEWER_TEXT_CHARS = 600
WRAPPER_PREFIXES = [
    re.compile(r'^\[T3 Code: the agent in T3 thread "[^"]*" sent this message, not the user\.\]\s*'),
    re.compile(r'^Act as the [\w-]+ sub-agent for this task\.\s*'),
]
AGENT_SENT = re.compile(r'^\[T3 Code: the agent in T3 thread|^Message Type: |^<subagent_notification|^<task-notification')
NOT_HUMAN = re.compile(
    r'^(?:<command-name>|<command-message>|<local-command|<system-reminder>|Context handoff|Caveat: |<turn_aborted'
    r'|Note: the T3 server restarted|# AGENTS\.md|<environment_context|<user_instructions|<INSTRUCTIONS|<skill>'
    r'|\[Request interrupted)')
STATUS_PING = re.compile(
    r'как там|что дальше|почему так долго|так долго|застрял|долго ещё|долго еще|ну что там|что там с|статус'
    r'|состояни|что происходит|где мы|есть прогресс|прогресс|сколько ещё|сколько еще|ты тут|ты здесь|жив\?'
    r"|\bstatus\b|how is it going|how's it going|what'?s next|what next|any progress|\bprogress\b|why so long"
    r'|taking so long|\bstuck\b|are you there|still working|where are we|\beta\b',
    re.I)

TOKEN_RE = re.compile(r'[\w./~${}*,@+-]+')
VAR_RE = re.compile(r'(?:^|[\s;&|(])([A-Za-z_][A-Za-z0-9_]*)=("[^"]*"|\'[^\']*\'|[^\s;&|]+)')
SEGMENT_SPLIT = re.compile(r'&&|\|\||[;|\n]')
VALIDATOR = 'validate_delivery.py'
SPAWN_TOOLS = {'Agent', 'Task', 'spawn_agent', 'create_thread', 'fork_thread', 'delegate_task',
               't3_thread_launch', 'create_threads'}
QUESTION_TOOLS = {'AskUserQuestion', 'request_user_input', 'request_user_input_async'}
SHELL_FUNCS = {'exec_command', 'shell', 'shell_command', 'container.exec', 'local_shell'}


# ---------------------------------------------------------------- pack layout

def load_pack():
    """Return (skill names, {canonical file: bytes}, {skill: [relative names]}) from the current checkout."""
    skills, sizes, names = set(HISTORIC_SKILLS), {}, collections.defaultdict(list)
    for skill_dir in sorted(PACK_ROOT.glob('*/*/')):
        if not skill_dir.is_dir():
            continue
        skills.add(skill_dir.name)
        for path in skill_dir.rglob('*'):
            if not path.is_file():
                continue
            rel = path.relative_to(skill_dir).parts
            if 'bundled' in rel or rel[-1] == 'LICENSE':
                continue
            if len(rel) == 1 or (len(rel) == 2 and rel[0] in SUBDIRS):
                key = skill_dir.name + '/' + '/'.join(rel)
                sizes[key] = path.stat().st_size
                names[skill_dir.name].append('/'.join(rel))
    return sorted(skills), sizes, dict(names)


PACK_SKILLS, PACK_SIZES, PACK_NAMES = load_pack()
PACK_SKILL_SET = set(PACK_SKILLS)


def expand_braces(token):
    m = re.search(r'\{([^{}]*,[^{}]*)\}', token)
    if not m:
        return [token]
    out = []
    for alt in m.group(1).split(','):
        out.extend(expand_braces(token[:m.start()] + alt + token[m.end():]))
    return out


def canon(path):
    """Map any path naming a pack file (source, installed, bundled copy) to '<skill>/<file>' keys."""
    path = path.strip('\'"`(),;:')
    if not path or ('.md' not in path and '.py' not in path):
        return []
    parts = [p for p in path.split('/') if p and p != '.']
    if len(parts) < 2:
        return []
    for i in range(len(parts) - 2, -1, -1):
        if parts[i] not in PACK_SKILL_SET:
            continue
        rest = parts[i + 1:]
        if len(rest) > 2 or (len(rest) == 2 and rest[0] not in SUBDIRS):
            return []
        skill, base = parts[i], rest[-1]
        if base == 'SKILL.reference.md':
            base = 'SKILL.md'
        rel = '/'.join(rest[:-1] + [base])
        known = PACK_NAMES.get(skill, [])
        if '*' in rel or '?' in rel:
            return [f'{skill}/{n}' for n in known if fnmatch.fnmatch(n, rel)]
        if not (base.endswith('.md') or base.endswith('.py')):
            return []
        # An unknown name counts only when it looks like a pack document (upper-case name),
        # so files a pack was removed from still count but a user's own notes never do.
        pack_like = re.fullmatch(r'[A-Z0-9][A-Z0-9_-]*\.md', base) is not None
        trusted = pack_like and ('/skills/' in '/' + path or 'bundled' in parts or skill in HISTORIC_SKILLS)
        if trusted or rel in known:
            return [f'{skill}/{rel}']
        return []
    return []


def shell_reads(cmd, cwd=''):
    """Pack files a shell command reads, and whether it runs the delivery validator."""
    if not cmd:
        return [], False
    vars_ = {}
    for m in VAR_RE.finditer(cmd):
        val = m.group(2).strip('"\'')
        for k, v in vars_.items():
            val = val.replace('${' + k + '}', v).replace('$' + k, v)
        vars_[m.group(1)] = val
    files, ran_validator = [], False
    for seg in SEGMENT_SPLIT.split(cmd):
        seg = seg.strip().lstrip('(').strip()
        words = seg.split()
        while words and ('=' in words[0] and not words[0].startswith('-') or words[0] in ('sudo', 'command', 'xargs', 'time')):
            words = words[1:]
        if not words:
            continue
        verb = os.path.basename(words[0])
        if VALIDATOR in seg and verb not in READ_VERBS:
            ran_validator = True
        for k, v in sorted(vars_.items(), key=lambda kv: -len(kv[0])):
            seg = seg.replace('${' + k + '}', v).replace('$' + k, v)
        if verb == 'cd' and len(words) > 1:
            target = seg.split(None, 1)[1].strip().strip('"\'')
            cwd = target if target.startswith(('/', '~')) else os.path.join(cwd, target)
            continue
        if verb not in READ_VERBS:
            continue
        for tok in TOKEN_RE.findall(seg):
            for t in expand_braces(tok):
                found = canon(t)
                if not found and cwd and not t.startswith(('/', '~', '$', '-')):
                    found = canon(os.path.join(cwd, t))
                files.extend(found)
    return files, ran_validator


# ---------------------------------------------------------------- session record

def new_session(provider, path):
    return {
        'provider': provider, 'path': path, 'id': None, 'parent': None, 'is_sub': False,
        'first_ts': None, 'last_ts': None, 'ts': [], 'cwd': '', 'branch': '',
        'brief': None, 'later_text': [], 'skill_args': [], 'agent_name': '', 'description': '', 'source': '',
        'events': [],  # ('read', canon, bytes, how) | ('compact',)
        'injected': [],  # canonical skill files injected, in order
        'usage': {'output': 0, 'input': 0, 'cache_read': 0, 'cache_write': 0},
        'questions': 0, 'subagents': 0, 'validator_runs': 0, 'human': [],
    }


def note_ts(rec, ts):
    if not ts:
        return
    rec['ts'].append(ts)
    if rec['first_ts'] is None or ts < rec['first_ts']:
        rec['first_ts'] = ts
    if rec['last_ts'] is None or ts > rec['last_ts']:
        rec['last_ts'] = ts


def add_human(rec, text):
    if rec['is_sub']:  # a subagent's user turns come from its parent agent
        return
    text = (text or '').strip()
    if not text or AGENT_SENT.match(text) or NOT_HUMAN.match(text):
        return
    short = len(text) <= SHORT_MESSAGE_CHARS
    rec['human'].append(bool(short and STATUS_PING.search(text)))


def text_blocks(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return '\n'.join(b.get('text', '') for b in content
                         if isinstance(b, dict) and b.get('type') in ('text', 'input_text') and isinstance(b.get('text'), str))
    return ''


# ---------------------------------------------------------------- Claude Code

def parse_claude(path):
    rec = new_session('claude', path)
    p = Path(path)
    rec['is_sub'] = p.parent.name == 'subagents'
    if rec['is_sub']:
        rec['id'] = 'claude:' + p.parent.parent.name + '/' + p.stem
        rec['parent'] = 'claude:' + p.parent.parent.name
        meta = p.with_name(p.stem + '.meta.json')
        if meta.exists():
            try:
                m = json.loads(meta.read_text())
                rec['description'] = m.get('description') or ''
                if m.get('parentAgentId'):
                    rec['parent'] = 'claude:' + p.parent.parent.name + '/agent-' + m['parentAgentId']
            except (OSError, ValueError):
                pass
    else:
        rec['id'] = 'claude:' + p.stem
    seen_msg, seen_tools, pending = set(), set(), {}
    with open(path, 'r', errors='replace') as fh:
        for line in fh:
            if not line.strip():
                continue
            try:
                o = json.loads(line)
            except ValueError:
                continue
            t = o.get('type')
            if t not in ('user', 'assistant', 'system'):
                continue
            note_ts(rec, o.get('timestamp'))
            rec['cwd'] = rec['cwd'] or o.get('cwd') or ''
            rec['branch'] = rec['branch'] or o.get('gitBranch') or ''
            msg = o.get('message') or {}
            content = msg.get('content')
            if t == 'system':
                if o.get('subtype') == 'compact_boundary':
                    rec['events'].append(('compact',))
                continue
            if t == 'assistant':
                mid = msg.get('id')
                if mid and mid not in seen_msg:
                    seen_msg.add(mid)
                    u = msg.get('usage') or {}
                    rec['usage']['output'] += u.get('output_tokens') or 0
                    rec['usage']['input'] += u.get('input_tokens') or 0
                    rec['usage']['cache_read'] += u.get('cache_read_input_tokens') or 0
                    rec['usage']['cache_write'] += u.get('cache_creation_input_tokens') or 0
                for b in content if isinstance(content, list) else []:
                    if not isinstance(b, dict) or b.get('type') != 'tool_use' or b.get('id') in seen_tools:
                        continue
                    seen_tools.add(b.get('id'))
                    name = b.get('name') or ''
                    short = name.rsplit('__', 1)[-1]
                    inp = b.get('input') or {}
                    if short in SPAWN_TOOLS:
                        rec['subagents'] += 1
                    if short in QUESTION_TOOLS:
                        rec['questions'] += 1
                    if name == 'Skill':
                        rec['skill_args'].append(str(inp.get('args') or '')[:600])
                    elif name == 'Read':
                        files = canon(str(inp.get('file_path') or ''))
                        if files:
                            pending[b.get('id')] = (files, 'Read')
                            rec['events'].append(('pending', b.get('id')))
                    elif name == 'Bash':
                        files, ran = shell_reads(str(inp.get('command') or ''), rec['cwd'])
                        rec['validator_runs'] += ran
                        if files:
                            pending[b.get('id')] = (files, 'shell')
                            rec['events'].append(('pending', b.get('id')))
                continue
            # user records
            if isinstance(content, list) and any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in content):
                for b in content:
                    if isinstance(b, dict) and b.get('type') == 'tool_result' and b.get('tool_use_id') in pending:
                        files, how = pending.pop(b['tool_use_id'])
                        n = len(text_blocks(b.get('content')))
                        idx = rec['events'].index(('pending', b['tool_use_id']))
                        share = n / len(files)
                        rec['events'][idx:idx + 1] = [('read', f, share, how) for f in files]
                continue
            text = text_blocks(content)
            if o.get('isMeta'):
                m = re.match(r'Base directory for this skill: (\S+)', text)
                if m:
                    skill = os.path.basename(m.group(1).rstrip('/'))
                    if skill in PACK_SKILL_SET:
                        key = skill + '/SKILL.md'
                        rec['injected'].append(key)
                        rec['events'].append(('read', key, len(text), 'inject'))
                continue
            if o.get('isCompactSummary'):
                continue
            if rec['brief'] is None and text.strip():
                rec['brief'] = text[:4000]
            elif len(rec['later_text']) < LATER_TEXTS:
                rec['later_text'].append(text[:1000])
            add_human(rec, text)
    events = []
    for e in rec['events']:  # reads whose result never arrived still count, without bytes
        if e[0] == 'pending':
            files, how = pending[e[1]]
            events.extend(('read', f, 0, how) for f in files)
        else:
            events.append(e)
    rec['events'] = events
    return rec


# ---------------------------------------------------------------- Codex

def open_lines(path):
    if path.endswith('.zst'):
        proc = subprocess.Popen(['zstd', '-dcq', path], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                bufsize=1 << 20)
        try:
            yield from proc.stdout
        finally:
            proc.stdout.close()
            proc.wait()
    else:
        with open(path, 'rb') as fh:
            yield from fh


def parse_codex(path):
    rec = new_session('codex', path)
    hist_start, have_meta = 0, False
    cmdexec, calls, outputs = [], [], {}
    token_total = None
    for n, raw in enumerate(open_lines(path)):
        try:
            d = json.loads(raw)
        except ValueError:
            continue
        t = d.get('type')
        p = d.get('payload')
        if t == 'session_meta':
            if not have_meta and isinstance(p, dict):
                have_meta = True
                hist_start = p.get('subagent_history_start_ordinal') or 0
                rec['id'] = 'codex:' + str(p.get('id') or path)
                if p.get('parent_thread_id'):
                    rec['parent'] = 'codex:' + p['parent_thread_id']
                rec['agent_name'] = (p.get('agent_path') or '').rsplit('/', 1)[-1]
                rec['source'] = p.get('thread_source') or ''
                rec['is_sub'] = bool(p.get('parent_thread_id')) and rec['source'] in ('subagent', '')
                rec['cwd'] = p.get('cwd') or ''
                rec['branch'] = ((p.get('git') or {}).get('branch') or '') if isinstance(p.get('git'), dict) else ''
            continue
        ordinal = d.get('ordinal', n)
        if hist_start and isinstance(ordinal, int) and ordinal < hist_start:
            continue
        if not isinstance(p, dict):
            if t == 'compacted':
                rec['events'].append(('compact',))
            continue
        note_ts(rec, d.get('timestamp'))
        pt = p.get('type')
        if t == 'compacted':
            rec['events'].append(('compact',))
        elif t == 'event_msg':
            if pt == 'token_count':
                tot = (p.get('info') or {}).get('total_token_usage')
                if tot:
                    token_total = tot
            elif pt == 'item_completed':
                item = p.get('item') or {}
                it = item.get('type')
                if it == 'CommandExecution':
                    cmd = item.get('command')
                    if isinstance(cmd, list):
                        cmd = ' '.join(cmd[2:]) if len(cmd) > 2 and cmd[1] in ('-lc', '-c') else ' '.join(cmd)
                    item_cwd = str(item.get('cwd') or rec['cwd']).replace('file://', '')
                    cmdexec.append((item_cwd, str(cmd or ''), len(item.get('aggregated_output') or '')))
                    rec['events'].append(('slot', 'cmdexec', len(cmdexec) - 1))
                elif it == 'McpToolCall':
                    tool = item.get('tool') or ''
                    if tool in SPAWN_TOOLS:
                        rec['subagents'] += 1
                    if tool in QUESTION_TOOLS:
                        rec['questions'] += 1
        elif t == 'response_item':
            if pt == 'message' and p.get('role') == 'user':
                kinds = (p.get('internal_chat_message_metadata_passthrough') or {}).get('content_item_kinds') or []
                for i, c in enumerate(p.get('content') or []):
                    txt = c.get('text') if isinstance(c, dict) else None
                    if not isinstance(txt, str):
                        continue
                    kind = kinds[i] if i < len(kinds) else None
                    if (kind and 'skill' in kind and 'host_skills' not in kind) or txt.startswith('<skill>'):
                        m = re.search(r'<path>([^<]+)</path>', txt[:2000])
                        keys = canon(m.group(1)) if m else []
                        if not keys:
                            nm = re.search(r'<name>([\w-]+)</name>', txt[:500])
                            if nm and nm.group(1) in PACK_SKILL_SET:
                                keys = [nm.group(1) + '/SKILL.md']
                        for key in keys:
                            rec['injected'].append(key)
                            rec['events'].append(('read', key, len(txt), 'inject'))
                        continue
                    if kind not in (None, 'user.text', 'unknown'):
                        continue
                    if NOT_HUMAN.match(txt):
                        continue
                    if rec['brief'] is None and txt.strip():
                        rec['brief'] = txt[:4000]
                    elif len(rec['later_text']) < LATER_TEXTS:
                        rec['later_text'].append(txt[:1000])
                    add_human(rec, txt)
            elif pt in ('function_call', 'custom_tool_call', 'local_shell_call'):
                name = p.get('name') or pt
                if name in SPAWN_TOOLS:
                    rec['subagents'] += 1
                if name in QUESTION_TOOLS:
                    rec['questions'] += 1
                cmd = None
                if pt == 'local_shell_call':
                    cmd = ' '.join((p.get('action') or {}).get('command') or [])
                elif name in SHELL_FUNCS:
                    try:
                        a = json.loads(p.get('arguments') or '{}')
                    except ValueError:
                        a = {}
                    cmd = a.get('cmd') or a.get('command') or ''
                    if isinstance(cmd, list):
                        cmd = ' '.join(cmd[2:]) if len(cmd) > 2 and cmd[1] in ('-lc', '-c') else ' '.join(cmd)
                if cmd is not None:
                    try:
                        workdir = json.loads(p.get('arguments') or '{}').get('workdir') if pt == 'function_call' else None
                    except (ValueError, AttributeError):
                        workdir = None
                    calls.append((workdir or rec['cwd'], str(cmd), p.get('call_id')))
                    rec['events'].append(('slot', 'call', len(calls) - 1))
            elif pt in ('function_call_output', 'local_shell_call_output'):
                o = p.get('output')
                outputs[p.get('call_id')] = len(o if isinstance(o, str) else json.dumps(o))
                if isinstance(o, str) and o.startswith('<codex_delegation>'):
                    rec['later_text'].insert(0, o[:4000])  # plaintext brief of a Codex Desktop thread
    # Prefer executed-command records; older sessions only have function calls.
    use = 'cmdexec' if cmdexec else 'call'
    events = []
    for e in rec['events']:
        if e[0] != 'slot':
            events.append(e)
            continue
        if e[1] != use:
            continue
        if use == 'cmdexec':
            cwd, cmd, nbytes = cmdexec[e[2]]
        else:
            cwd, cmd, cid = calls[e[2]]
            nbytes = outputs.get(cid, 0)
        files, ran = shell_reads(cmd, cwd)
        rec['validator_runs'] += ran
        if files:
            share = nbytes / len(files)
            events.extend(('read', f, share, 'shell') for f in files)
    rec['events'] = events
    if token_total:
        inp = token_total.get('input_tokens') or 0
        cached = token_total.get('cached_input_tokens') or 0
        rec['usage'] = {'output': token_total.get('output_tokens') or 0, 'input': max(0, inp - cached),
                        'cache_read': cached, 'cache_write': token_total.get('cache_write_input_tokens') or 0}
    if rec['id'] is None:
        rec['id'] = 'codex:' + path
    return rec


# ---------------------------------------------------------------- discovery

def day(ts):
    return (ts or '')[:10]


def claude_files(roots, since):
    floor = dt.datetime.fromisoformat(since).timestamp() - 86400
    out = []
    for root in roots:
        for path in glob.glob(os.path.join(root, '**', '*.jsonl'), recursive=True):
            try:
                if os.path.getmtime(path) >= floor:
                    out.append(path)
            except OSError:
                pass
    return out


def codex_files(roots, since, until):
    lo = (dt.date.fromisoformat(since) - dt.timedelta(days=1)).isoformat()
    hi = (dt.date.fromisoformat(until) + dt.timedelta(days=1)).isoformat()
    out = []
    for root in roots:
        for dp, _, fns in os.walk(root):
            for fn in fns:
                m = re.match(r'rollout-(\d{4}-\d{2}-\d{2})T.*\.jsonl(\.zst)?$', fn)
                if m and lo <= m.group(1) <= hi:
                    out.append(os.path.join(dp, fn))
    return out


def parse_any(job):
    provider, path = job
    try:
        return parse_claude(path) if provider == 'claude' else parse_codex(path)
    except Exception as exc:  # keep the run going; report only the count
        return {'error': type(exc).__name__}


# ---------------------------------------------------------------- classification

def strip_wrappers(text):
    text = text or ''
    for rx in WRAPPER_PREFIXES:
        text = rx.sub('', text, count=1)
    return text


def earliest_role(text):
    best = None
    for role, rx in ROLE_TEXT:
        m = rx.search(text)
        if m and role in COORDINATORS and m.start() >= COORDINATOR_TEXT_CHARS:
            m = None
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), role)
    return best[1] if best else None


_PACK_CHECKOUT = {}


def is_pack_checkout(cwd):
    """True when cwd, or a directory directly inside it, holds a skill pack with delivery skills."""
    if not cwd:
        return False
    if cwd not in _PACK_CHECKOUT:
        found = False
        for pattern in ('skills/*/deliver-ticket/SKILL.md', '*/skills/*/deliver-ticket/SKILL.md',
                        'skills/*/coordinate-delivery/SKILL.md', '*/skills/*/coordinate-delivery/SKILL.md'):
            if glob.glob(os.path.join(glob.escape(cwd), pattern)):
                found = True
                break
        _PACK_CHECKOUT[cwd] = found
    return _PACK_CHECKOUT[cwd]


def classify(rec):
    """Assign one of ROLES. Explicit invocation beats brief text, which beats the files read."""
    brief = strip_wrappers(rec['brief'])[:REVIEWER_TEXT_CHARS]
    if NOT_DELIVERY_TEXT.search(brief[:400]) or rec['source'] == 'guardian_review':
        return 'other'
    if is_pack_checkout(rec['cwd']):
        return 'other'  # working on a skill pack, not delivering with it
    for key in rec['injected']:
        if key == 'deliver-spec/SKILL.md':
            return 'deliver-spec-coordinator'
        if key in ('deliver-ticket/SKILL.md', 'coordinate-delivery/SKILL.md'):
            return 'deliver-ticket-coordinator'
    files = {e[1] for e in rec['events'] if e[0] == 'read'}
    role = text_role(rec, brief) or file_role(rec, files)
    if role not in COORDINATORS and rec['subagents'] >= ORCHESTRATING_SUBAGENTS:
        # A session that starts several agents orchestrates; workers do not.
        return coordinator_by_files(files) or 'other'
    return role or 'other'


def text_role(rec, brief):
    for text in (' '.join(rec['skill_args']), rec['description']):
        role = earliest_role(text)
        if role:
            return role
    if rec['agent_name']:
        for role, rx in AGENT_NAME:
            if rx.search(rec['agent_name']):
                return role
    return earliest_role(brief)


def coordinator_by_files(files):
    if 'deliver-spec/SKILL.md' in files:
        return 'deliver-spec-coordinator'
    if files & {'deliver-ticket/SKILL.md', 'coordinate-delivery/SKILL.md'}:
        return 'deliver-ticket-coordinator'
    return None


def file_role(rec, files):
    for key, role in (('code-review/STANDARDS-REVIEWER.md', 'standards-reviewer'),
                      ('code-review/SPEC-REVIEWER.md', 'spec-reviewer')):
        if key in files:
            return role
    if rec['is_sub'] and 'federated-workflow/WORK-TRACKER-CONTEXT-ASSEMBLY.md' in files:
        return 'context-assembly'  # coordinators read it too, so only trust it for delegated agents
    if not rec['is_sub'] and coordinator_by_files(files):
        return coordinator_by_files(files)
    if 'implement/SKILL.md' in files and not files & {'deliver-ticket/SKILL.md', 'deliver-spec/SKILL.md'}:
        return 'implementer'
    return None


def ticket_of(rec, ticket_rx, known):
    for text in rec['skill_args'] + [strip_wrappers(rec['brief']), rec['description']] + rec['later_text']:
        for m in ticket_rx.finditer(text or ''):
            key = m.group(0)
            if key.split('-')[0].upper() not in TICKET_STOP_PREFIXES:
                return key
    for text in (rec['branch'], rec['cwd']):
        for m in ticket_rx.finditer((text or '').upper()):
            if m.group(0) in known:
                return m.group(0)
    return None


# ---------------------------------------------------------------- metrics

def active_minutes(stamps):
    secs = []
    for s in stamps:
        try:
            secs.append(dt.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp())
        except ValueError:
            pass
    secs.sort()
    total = sum(b - a for a, b in zip(secs, secs[1:]) if b - a < ACTIVE_GAP_SECONDS)
    return total / 60


def session_metrics(rec, role):
    reads = [e for e in rec['events'] if e[0] == 'read']
    per_file = collections.Counter(e[1] for e in reads)
    compact_seen, reread_after_compaction = False, False
    own_skill = {'deliver-ticket-coordinator': ('deliver-ticket/SKILL.md', 'coordinate-delivery/SKILL.md'),
                 'deliver-spec-coordinator': ('deliver-spec/SKILL.md',)}.get(role, ())
    for e in rec['events']:
        if e[0] == 'compact':
            compact_seen = True
        elif compact_seen and e[1] in own_skill:
            reread_after_compaction = True
    n_compact = sum(1 for e in rec['events'] if e[0] == 'compact')
    files = set(per_file)
    m = {
        'pack_files_distinct': len(files),
        'pack_read_events': len(reads),
        'pack_bytes_read': round(sum(e[2] for e in reads)),
        'pack_bytes_distinct_current': sum(PACK_SIZES.get(f, 0) for f in files),
        'pack_rereads': sum(c - 1 for c in per_file.values()),
        'output_tokens': rec['usage']['output'],
        'input_tokens_uncached': rec['usage']['input'],
        'cache_read_tokens': rec['usage']['cache_read'],
        'cache_write_tokens': rec['usage']['cache_write'],
        'compactions': n_compact,
        'active_minutes': round(active_minutes(rec['ts']), 1),
        'human_questions': rec['questions'],
        'subagents_started': rec['subagents'],
        'human_messages': len(rec['human']),
        'status_pings': sum(rec['human']),
        'validator_runs': rec['validator_runs'],
    }
    flags = {'ran_validator': rec['validator_runs'] > 0, 'compacted': n_compact > 0}
    if role == 'implementer':
        flags['read_tdd_skill'] = 'tdd/SKILL.md' in files
    if role in REVIEWERS:
        flags['read_code_review_skill'] = 'code-review/SKILL.md' in files
    if role == 'standards-reviewer':
        flags['read_codebase_design_skill'] = 'codebase-design/SKILL.md' in files
    if role in COORDINATORS and n_compact:
        flags['reread_own_skill_after_compaction'] = reread_after_compaction
    return m, flags, files


def pct(values, q):
    xs = sorted(values)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
    return round(xs[lo] + (xs[hi] - xs[lo]) * (k - lo), 1)


def describe(values):
    if not values:
        return {'n': 0}
    return {'n': len(values), 'median': pct(values, 0.5), 'p90': pct(values, 0.9), 'max': max(values),
            'total': round(sum(values), 1), 'mean': round(statistics.fmean(values), 1)}


def aggregate(rows):
    out = {}
    for role in ROLES:
        rs = [r for r in rows if r['role'] == role]
        entry = {'sessions': len(rs), 'subagent_sessions': sum(1 for r in rs if r['is_sub'])}
        if rs:
            entry['metrics'] = {k: describe([r['m'][k] for r in rs]) for k in rs[0]['m']}
            flag_names = sorted({k for r in rs for k in r['flags']})
            entry['flags'] = {}
            for k in flag_names:
                elig = [r['flags'][k] for r in rs if k in r['flags']]
                entry['flags'][k] = {'eligible': len(elig), 'count': sum(elig),
                                     'share': round(sum(elig) / len(elig), 3) if elig else None}
            freq = collections.Counter(f for r in rs for f in r['files'])
            entry['file_session_share'] = {f: round(c / len(rs), 3) for f, c in freq.most_common(30)}
        out[role] = entry
    return out


def ticket_stats(rows):
    per = collections.defaultdict(collections.Counter)
    for r in rows:
        if r['ticket'] and r['role'] in DELIVERY_ROLES:
            per[r['ticket']][r['role']] += 1
    delivery = {k: c for k, c in per.items()
                if c['deliver-ticket-coordinator'] or c['implementer'] or c['standards-reviewer'] or c['spec-reviewer']}
    res = {'delivery_tickets': len(delivery)}
    for role, name in (('standards-reviewer', 'standards_sessions_per_ticket'),
                       ('spec-reviewer', 'spec_sessions_per_ticket'),
                       ('implementer', 'implementer_sessions_per_ticket'),
                       ('deliver-ticket-coordinator', 'coordinator_sessions_per_ticket')):
        res[name] = describe([c[role] for c in delivery.values()])
    res['review_sessions_per_ticket'] = describe(
        [c['standards-reviewer'] + c['spec-reviewer'] for c in delivery.values()])
    return res


# ---------------------------------------------------------------- output

def fmt(v):
    if v is None:
        return '-'
    if isinstance(v, float):
        if abs(v) >= 1000:
            return f'{v:,.0f}'
        return f'{v:g}'
    if isinstance(v, int) and abs(v) >= 1000:
        return f'{v:,}'
    return str(v)


def summary_md(result):
    w = result['window']
    lines = [f"# Delivery history metrics {w['since']} to {w['until']}", '',
             f"Generated {result['generated_at']} by `evals/history/collect.py` (schema {SCHEMA_VERSION}). "
             'Sessions are counted by start date. Medians and p90 are per session.', '']
    inp = result['inputs']
    lines += ['| Input | Value |', '|---|---|'] + [f'| {k} | {fmt(v)} |' for k, v in inp.items()] + ['']
    cols = [('sessions', None), ('pack_files_distinct', 'median'), ('pack_bytes_read', 'median'),
            ('pack_rereads', 'median'), ('output_tokens', 'median'), ('input_tokens_uncached', 'median'),
            ('cache_read_tokens', 'median'), ('compactions', 'total'), ('active_minutes', 'median'),
            ('human_questions', 'total'), ('subagents_started', 'median')]
    for scope, groups in result['groups'].items():
        lines += [f'## Sessions by role: {scope}', '',
                  '| Role | ' + ' | '.join(c if s is None else f'{c} {s}' for c, s in cols) + ' |',
                  '|---' * (len(cols) + 1) + '|']
        for role, g in groups.items():
            if not g['sessions']:
                continue
            cells = [fmt(g['sessions']) if c == 'sessions' else fmt(g['metrics'][c].get(s)) for c, s in cols]
            lines.append(f'| {role} | ' + ' | '.join(cells) + ' |')
        lines += ['', '| Role | Flag | Count / eligible | Share |', '|---|---|---|---|']
        for role, g in groups.items():
            for k, f in (g.get('flags') or {}).items():
                lines.append(f"| {role} | {k} | {f['count']} / {f['eligible']} | {fmt(f['share'])} |")
        lines.append('')
        for role in COORDINATORS:
            g = groups[role]
            if g['sessions']:
                m = g['metrics']
                lines.append(f"{role}: status pings total {fmt(m['status_pings']['total'])}, "
                             f"median {fmt(m['status_pings']['median'])}; human messages median "
                             f"{fmt(m['human_messages']['median'])}.")
        lines.append('')
    lines += ['## Review sessions per delivery ticket', '',
              '| Scope | Metric | Tickets | Median | p90 | Max | Total |', '|---|---|---|---|---|---|---|']
    for scope, t in result['tickets'].items():
        for k, v in t.items():
            if isinstance(v, dict):
                lines.append(f"| {scope} | {k} | {v.get('n', 0)} | {fmt(v.get('median'))} | {fmt(v.get('p90'))} | "
                             f"{fmt(v.get('max'))} | {fmt(v.get('total'))} |")
    lines += ['', '## Most-read pack files (share of sessions, all providers)', '']
    for role, g in result['groups']['all'].items():
        if role == 'other' or not g.get('file_session_share'):
            continue
        top = ', '.join(f'`{f}` {s:.0%}' for f, s in list(g['file_session_share'].items())[:12])
        lines.append(f'- **{role}**: {top}')
    return '\n'.join(lines) + '\n'


def inside(path, parent):
    try:
        Path(path).resolve().relative_to(Path(parent).resolve())
        return True
    except ValueError:
        return False


def main(argv=None):
    home = Path.home()
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--since', required=True, help='first session start date, YYYY-MM-DD (UTC)')
    ap.add_argument('--until', required=True, help='last session start date, YYYY-MM-DD inclusive (UTC)')
    ap.add_argument('--out', required=True, help='output directory, outside the repository')
    ap.add_argument('--claude-root', action='append', help='Claude projects directory (repeatable)')
    ap.add_argument('--codex-root', action='append', help='Codex sessions directory (repeatable)')
    ap.add_argument('--ticket-pattern', default=r'[A-Z][A-Z0-9]+-\d+')
    ap.add_argument('--workers', type=int, default=os.cpu_count() or 4)
    args = ap.parse_args(argv)
    dt.date.fromisoformat(args.since)
    dt.date.fromisoformat(args.until)

    claude_roots = args.claude_root
    if claude_roots is None:
        claude_roots = [str(home / '.claude' / 'projects')] + sorted(
            glob.glob(str(home / '.t3' / 'userdata' / 'providers' / '*' / 'projects')))
    codex_roots = args.codex_root or [str(home / '.codex' / 'sessions'), str(home / '.codex' / 'archived_sessions')]
    claude_roots = [r for r in claude_roots if os.path.isdir(r)]
    codex_roots = [r for r in codex_roots if os.path.isdir(r)]
    out = Path(args.out).expanduser().resolve()
    for forbidden in [REPO_ROOT] + claude_roots + codex_roots:
        if inside(out, forbidden):
            ap.error('--out must be outside the repository and the history stores')
    ticket_rx = re.compile(args.ticket_pattern)

    started = dt.datetime.now(dt.timezone.utc)
    jobs = [('claude', p) for p in claude_files(claude_roots, args.since)]
    cfiles = codex_files(codex_roots, args.since, args.until)
    zstd = shutil.which('zstd')
    skipped_zst = 0
    if not zstd:
        skipped_zst = sum(1 for p in cfiles if p.endswith('.zst'))
        if skipped_zst:
            print(f'warning: zstd not found; skipping {skipped_zst} compressed Codex files', file=sys.stderr)
        cfiles = [p for p in cfiles if not p.endswith('.zst')]
    jobs += [('codex', p) for p in sorted(cfiles, key=lambda p: -os.path.getsize(p))]

    recs, errors = [], 0
    if args.workers > 1 and len(jobs) > 1:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            results = list(ex.map(parse_any, jobs, chunksize=4))
    else:
        results = [parse_any(j) for j in jobs]
    for r in results:
        if 'error' in r:
            errors += 1
        else:
            recs.append(r)

    # Codex keeps some threads in both sessions/ and archived_sessions/: keep the copy with more events.
    best = {}
    for r in recs:
        k = r['id']
        if k not in best or len(r['ts']) > len(best[k]['ts']):
            best[k] = r
    recs = [r for r in best.values() if r['first_ts'] and args.since <= day(r['first_ts']) <= args.until]

    known = set()
    for r in recs:
        for text in r['skill_args'] + [r['brief'] or '', r['description']] + r['later_text']:
            known.update(m.group(0) for m in ticket_rx.finditer(text))
    by_id = {r['id']: r for r in recs}
    rows = []
    for r in recs:
        r['role'] = classify(r)
        r['ticket'] = ticket_of(r, ticket_rx, known)
    for r in recs:  # subagents inherit the parent's ticket when their brief names none
        seen, cur = set(), r
        while not r['ticket'] and cur.get('parent') in by_id and cur['parent'] not in seen:
            seen.add(cur['parent'])
            cur = by_id[cur['parent']]
            r['ticket'] = cur['ticket']
    for r in recs:
        m, flags, files = session_metrics(r, r['role'])
        rows.append({'provider': r['provider'], 'role': r['role'], 'is_sub': r['is_sub'], 'ticket': r['ticket'],
                     'm': m, 'flags': flags, 'files': files})

    finished = dt.datetime.now(dt.timezone.utc)
    result = {
        'schema_version': SCHEMA_VERSION,
        'generated_at': finished.isoformat(timespec='seconds'),
        'window': {'since': args.since, 'until': args.until, 'basis': 'session start date (UTC)'},
        'parameters': {'ticket_pattern': args.ticket_pattern, 'active_gap_seconds': ACTIVE_GAP_SECONDS,
                       'short_message_chars': SHORT_MESSAGE_CHARS, 'pack_skills': PACK_SKILLS},
        'inputs': {
            'claude_roots': len(claude_roots), 'codex_roots': len(codex_roots),
            'files_scanned': len(jobs), 'files_unreadable': errors, 'codex_zst_skipped': skipped_zst,
            'sessions_in_window': len(rows),
            'claude_sessions': sum(1 for r in rows if r['provider'] == 'claude'),
            'codex_sessions': sum(1 for r in rows if r['provider'] == 'codex'),
            'runtime_seconds': round((finished - started).total_seconds(), 1),
        },
        'groups': {scope: aggregate([r for r in rows if scope == 'all' or r['provider'] == scope])
                   for scope in ('all', 'claude', 'codex')},
        'tickets': {scope: ticket_stats([r for r in rows if scope == 'all' or r['provider'] == scope])
                    for scope in ('all', 'claude', 'codex')},
    }
    out.mkdir(parents=True, exist_ok=True)
    (out / 'metrics.json').write_text(json.dumps(result, indent=1, ensure_ascii=False) + '\n')
    (out / 'summary.md').write_text(summary_md(result))

    inp = result['inputs']
    print(f"files scanned {inp['files_scanned']}, sessions in window {inp['sessions_in_window']} "
          f"(claude {inp['claude_sessions']}, codex {inp['codex_sessions']}), unreadable {errors}, "
          f"runtime {inp['runtime_seconds']} s")
    for role, g in result['groups']['all'].items():
        print(f'  {role}: {g["sessions"]}')
    print(f'wrote metrics.json and summary.md to {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
