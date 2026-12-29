import pytest
from workflow_sentinel.scanner import scan_file

def test_scan_file_reports_yaml_syntax_errors(tmp_path):
    workflow = tmp_path / 'broken.yml'
    workflow.write_text('jobs: [', encoding='utf-8')
    with pytest.raises(ValueError, match='Cannot read workflow'):
        scan_file(workflow)

def test_scan_file_reports_empty_document(tmp_path):
    workflow = tmp_path / 'empty.yml'
    workflow.write_text('', encoding='utf-8')
    with pytest.raises(ValueError, match='mapping'):
        scan_file(workflow)
