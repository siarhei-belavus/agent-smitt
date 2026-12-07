from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'evals' / 'history'))

import collect  # noqa: E402
import compare  # noqa: E402

TS = '2030-01-10T10:{:02d}:00.000Z'
CWD = '/nonexistent/product-repo'


def write_jsonl(path: Path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(''.join(json.dumps(r) + '\n' for r in records))


def claude_user(minute, text, **extra):
    return {'type': 'user', 'timestamp': TS.format(minute), 'cwd': CWD, 'sessionId': 's',
            'message': {'role': 'user', 'content': text}, **extra}


def claude_tool(minute, msg_id, tool_id, name, inp, usage=None):
    return {'type': 'assistant', 'timestamp': TS.format(minute), 'cwd': CWD,
            'message': {'id': msg_id, 'role': 'assistant', 'usage': usage or {},
                        'content': [{'type': 'tool_use', 'id': tool_id, 'name': name, 'input': inp}]}}


def claude_result(minute, tool_id, text):
    return {'type': 'user', 'timestamp': TS.format(minute), 'cwd': CWD,
            'message': {'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': tool_id, 'content': text}]}}


def codex_line(minute, type_, payload, ordinal):
    return {'timestamp': TS.format(minute), 'ordinal': ordinal, 'type': type_, 'payload': payload}


class HistoryCollectTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='history collect ')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.claude = self.root / 'claude' / 'projects'
        self.codex = self.root / 'codex' / 'sessions'
        self.out = self.root / 'out'
        self.write_claude()
        self.write_codex()
        stamp = 1894269600  # 2030-01-10; collect.py skips Claude files last modified before --since
        for path in self.root.rglob('*.jsonl'):
            os.utime(path, (stamp, stamp))

    def write_claude(self):
        project = self.claude / '-nonexistent-product-repo'
        usage = {'input_tokens': 10, 'output_tokens': 100, 'cache_read_input_tokens': 1000,
                 'cache_creation_input_tokens': 50}
        write_jsonl(project / 'main-1.jsonl', [
            claude_user(0, '/deliver-ticket ABC-123'),
            claude_tool(1, 'm1', 't1', 'Skill', {'skill': 'deliver-ticket', 'args': 'ABC-123'}, usage),
            # The same assistant message is logged twice; its usage must count once.
            claude_tool(1, 'm1', 't1', 'Skill', {'skill': 'deliver-ticket', 'args': 'ABC-123'}, usage),
            claude_result(1, 't1', 'Launching skill: deliver-ticket'),
            claude_user(1, 'Base directory for this skill: /home/u/.claude/skills/deliver-ticket\n\nBody',
                        isMeta=True),
            claude_tool(2, 'm2', 't2', 'Agent', {'prompt': 'You are the Implementation Agent for ABC-123.'},
                        {'input_tokens': 5, 'output_tokens': 20}),
            claude_user(3, 'как там?'),
            claude_tool(4, 'm3', 't3', 'AskUserQuestion', {'questions': []}),
        ])
        write_jsonl(project / 'main-1' / 'subagents' / 'agent-a1.jsonl', [
            claude_user(2, 'You are the Implementation Agent for one Repository Delivery of ticket ABC-123.'),
            claude_tool(3, 'i1', 'r1', 'Read', {'file_path': '/home/u/.claude/skills/implement/SKILL.md'},
                        {'output_tokens': 7}),
            claude_result(3, 'r1', 'x' * 300),
            claude_tool(4, 'i2', 'r2', 'Bash',
                        {'command': 'cat /home/u/.claude/skills/implement/references/bundled/tdd/SKILL.reference.md'}),
            claude_result(4, 'r2', 'y' * 200),
            claude_tool(5, 'i3', 'r3', 'Read', {'file_path': '/home/u/.claude/skills/implement/SKILL.md'}),
            claude_result(5, 'r3', 'x' * 300),
        ])
        write_jsonl(project / 'main-2.jsonl', [
            claude_user(10, 'Invoke the `code-review` skill (Skill tool) in **Standards only** mode for ABC-123.'),
            claude_tool(11, 'c1', 'k1', 'Skill', {'skill': 'code-review', 'args': 'Standards only mode'}),
            claude_result(11, 'k1', 'Launching skill: code-review'),
            claude_user(11, 'Base directory for this skill: /home/u/.claude/skills/code-review\n\nBody', isMeta=True),
        ])

    def write_codex(self):
        day = self.codex / '2030' / '01' / '10'
        meta = {'id': 'child-1', 'parent_thread_id': 'root-x', 'thread_source': 'subagent',
                'agent_path': '/root/standards_api', 'cwd': CWD}
        write_jsonl(day / 'rollout-2030-01-10T10-00-00-child-1.jsonl', [
            codex_line(0, 'session_meta', meta, 0),
            codex_line(1, 'event_msg', {'type': 'item_completed', 'item': {
                'type': 'CommandExecution', 'command': ['/bin/zsh', '-lc',
                                                       'sed -n 1,200p ~/.codex/skills/code-review/STANDARDS-REVIEWER.md'],
                'aggregated_output': 'z' * 400, 'cwd': CWD}}, 1),
            codex_line(2, 'compacted', {'message': ''}, 2),
            codex_line(3, 'event_msg', {'type': 'token_count', 'info': {'total_token_usage': {
                'input_tokens': 5000, 'cached_input_tokens': 4000, 'output_tokens': 300}}}, 3),
        ])

    def run_collect(self):
        argv = ['--since', '2030-01-10', '--until', '2030-01-10', '--out', str(self.out),
                '--claude-root', str(self.claude), '--codex-root', str(self.codex), '--workers', '1']
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(collect.main(argv), 0)
        return json.loads((self.out / 'metrics.json').read_text())

    def test_roles_flags_and_tokens(self):
        m = self.run_collect()
        claude = m['groups']['claude']
        self.assertEqual(claude['deliver-ticket-coordinator']['sessions'], 1)
        self.assertEqual(claude['implementer']['sessions'], 1)
        self.assertEqual(claude['standards-reviewer']['sessions'], 1)
        self.assertEqual(m['groups']['codex']['standards-reviewer']['sessions'], 1)

        coord = claude['deliver-ticket-coordinator']['metrics']
        self.assertEqual(coord['output_tokens']['total'], 120)
        self.assertEqual(coord['cache_read_tokens']['total'], 1000)
        self.assertEqual(coord['input_tokens_uncached']['total'], 15)
        self.assertEqual(coord['subagents_started']['total'], 1)
        self.assertEqual(coord['human_questions']['total'], 1)
        self.assertEqual(coord['status_pings']['total'], 1)

        impl = claude['implementer']
        self.assertEqual(impl['flags']['read_tdd_skill']['count'], 1)
        self.assertEqual(impl['metrics']['pack_files_distinct']['total'], 2)
        self.assertEqual(impl['metrics']['pack_rereads']['total'], 1)
        self.assertEqual(impl['metrics']['pack_bytes_read']['total'], 800)

        self.assertEqual(claude['standards-reviewer']['flags']['read_code_review_skill']['count'], 1)
        codex_std = m['groups']['codex']['standards-reviewer']
        self.assertEqual(codex_std['flags']['read_code_review_skill']['count'], 0)
        self.assertEqual(codex_std['metrics']['input_tokens_uncached']['total'], 1000)
        self.assertEqual(codex_std['metrics']['cache_read_tokens']['total'], 4000)
        self.assertEqual(codex_std['metrics']['compactions']['total'], 1)

        tickets = m['tickets']['claude']
        self.assertEqual(tickets['delivery_tickets'], 1)
        self.assertEqual(tickets['standards_sessions_per_ticket']['total'], 1)
        summary = (self.out / 'summary.md').read_text()
        self.assertNotIn('как там', summary)
        self.assertNotIn('ABC-123', summary)

    def test_refuses_output_inside_repository(self):
        argv = ['--since', '2030-01-10', '--until', '2030-01-10', '--out', str(ROOT / 'evals' / 'history' / 'x'),
                '--claude-root', str(self.claude), '--codex-root', str(self.codex)]
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            collect.main(argv)

    def test_compare_directions(self):
        baseline = self.run_collect()
        current = json.loads(json.dumps(baseline))
        impl = current['groups']['all']['implementer']
        impl['flags']['read_tdd_skill']['share'] = 0.0
        impl['metrics']['output_tokens']['median'] = 1
        std = current['groups']['all']['standards-reviewer']
        std['flags']['read_code_review_skill']['share'] = 0.0
        table = compare.compare(baseline, current)

        def verdict(key):
            line = next(l for l in table.splitlines() if l.startswith(f'| {key} |'))
            return line.rstrip(' |').rsplit('| ', 1)[-1]

        self.assertEqual(verdict('implementer / read_tdd_skill share'), 'worse')
        self.assertEqual(verdict('implementer / output_tokens median'), 'better')
        self.assertEqual(verdict('standards-reviewer / read_code_review_skill share'), 'better')
        self.assertEqual(compare.verdict(2, 3, compare.LOWER), 'worse')
        self.assertEqual(compare.verdict(2, 3, compare.HIGHER), 'better')


if __name__ == '__main__':
    unittest.main()


class CanonTest(unittest.TestCase):
    def test_user_notes_in_a_skill_directory_are_not_pack_files(self):
        self.assertEqual(collect.canon('/home/u/.claude/skills/research/ACME-merger-notes.md'), [])

    def test_removed_pack_documents_still_count(self):
        self.assertEqual(collect.canon('/home/u/.claude/skills/deliver-ticket/OLD-RECORDS.md'),
                         ['deliver-ticket/OLD-RECORDS.md'])
