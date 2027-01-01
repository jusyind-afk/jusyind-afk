"""Check the profile without making unauthenticated calls to other repos."""
from pathlib import Path
from xml.etree import ElementTree as ET
import re

ET.parse('banner.svg')
for file in ('README.md', 'README.zh-CN.md'):
    text = Path(file).read_text(encoding='utf-8')
    links = re.findall(r'\]\(([^)]+)\)', text)
    for link in links:
        assert link.startswith('https://') or Path(link).is_file(), link
    demos = ('flowpilot','ragforge','dataforge','tracedock','neural-lab','repo-canvas')
    assert 'https://jusyind-afk.github.io/ragforge/knowledge.html' in links
    assert 'https://jusyind-afk.github.io/ragforge/evaluation.html' in links
    assert any(link.startswith('https://jusyind-afk.github.io/blog/') for link in links)
    for name in (*demos,'splitprobe','leasequeue','ragcheck-local'):
        url = f'https://github.com/jusyind-afk/{name}'
        assert any(link == url or link.startswith(url + '/') for link in links), (file, name)
    for name in demos:
        assert f'https://jusyind-afk.github.io/{name}/' in links, (file, name)
