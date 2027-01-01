import pytest

from tools.import_incremental_german_source import merge_html_target


def test_preserve_localized_accessibility_attributes_with_new_german_script():
    old = '<div id="app" aria-label="Zeiger"><canvas title="Signal"></canvas><script>let n=1;</script></div>'
    target = '<div id="app" aria-label="Vettore"><canvas title="Segnale"></canvas><script>let n=1;</script></div>'
    new = old.replace('n=1', 'n=2')
    merged, stats = merge_html_target(old, new, target)
    assert 'aria-label="Vettore"' in merged
    assert 'title="Segnale"' in merged
    assert 'let n=2;' in merged
    assert stats['preserved_translated_attributes'] == 2


def test_changed_german_attribute_is_not_replaced_with_stale_translation():
    old = '<canvas aria-label="Altes Signal"></canvas>'
    target = '<canvas aria-label="Ancien signal"></canvas>'
    new = '<canvas aria-label="Neues Signal"></canvas>'
    merged, _ = merge_html_target(old, new, target)
    assert merged == new


@pytest.mark.parametrize('attribute', ['id', 'data-label'])
def test_functional_attribute_changes_in_target_still_block_import(attribute):
    old = f'<div {attribute}="original">Text</div>'
    target = f'<div {attribute}="modified">Texte</div>'
    with pytest.raises(RuntimeError, match='not structurally aligned'):
        merge_html_target(old, old, target)


def test_translations_inside_script_are_not_mistaken_for_html_attributes():
    old = '<script>const markup = `<div aria-label="Signal">`;</script>'
    target = old.replace('Signal', 'Segnale')
    with pytest.raises(RuntimeError, match='not structurally aligned'):
        merge_html_target(old, old, target)
