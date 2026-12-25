"""Reuse the approved exact-fragment localization, adapting the frequency swap."""
from pathlib import Path
import importlib.util
import argparse


def prepare(source: str, language: str, repository: Path) -> str:
    helper = repository / 'review/drawing_localization/2026-10-05/prepare_reviewed_drawing_tex.py'
    spec = importlib.util.spec_from_file_location('reviewed_drawing_648', helper)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    pairs = [(r'$f_1$ = 431,050', r'$f_1$ = 438,650'),
             (r'$f_2$ = 438,650', r'$f_2$ = 431,050')]
    for new, old in pairs:
        source = module.replace_once(source, new, old, '648 source')
    result = module.prepare_648(source, language)
    for new, old in pairs:
        result = module.replace_once(result, old, new, '648 localized')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    source = (args.repository / 'canonical/drawings/dr_ec2725d9655a/648.de.tex').read_text()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for language in ('fr', 'it'):
        (args.output_dir / f'648.{language}.tex').write_text(prepare(source, language, args.repository))

if __name__ == '__main__':
    main()
