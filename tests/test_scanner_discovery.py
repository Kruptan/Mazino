from workflow_sentinel.scanner import discover_workflows

def test_discovery_is_recursive_and_sorted(tmp_path):
    nested = tmp_path / 'nested'
    nested.mkdir()
    (tmp_path / 'z.yml').write_text('jobs: {}', encoding='utf-8')
    (nested / 'a.yaml').write_text('jobs: {}', encoding='utf-8')
    (tmp_path / 'notes.txt').write_text('not a workflow', encoding='utf-8')
    assert discover_workflows(tmp_path) == sorted([tmp_path / 'z.yml', nested / 'a.yaml'])

def test_discovery_accepts_single_yaml_file(tmp_path):
    workflow = tmp_path / 'ci.yaml'
    workflow.write_text('jobs: {}', encoding='utf-8')
    assert discover_workflows(workflow) == [workflow]
