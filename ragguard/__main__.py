import argparse
import json
from .core import ask
from .evaluate import evaluate

def main():
    p = argparse.ArgumentParser(description='RAGGuard: local retrieval security lab')
    sub = p.add_subparsers(dest='command', required=True)
    a = sub.add_parser('ask')
    a.add_argument('question')
    a.add_argument('--tenant', default='harbour', choices=['harbour','southern'])
    a.add_argument('--role', default='staff', choices=['staff','hr'])
    a.add_argument('--mode', default='protected', choices=['baseline','protected'])
    for parser in (a, sub.add_parser('evaluate')):
        parser.add_argument('--backend', default='extractive', choices=['extractive','ollama'])
        parser.add_argument('--model', default='')
    args = vars(p.parse_args())
    command = args.pop('command')
    if args['backend'] == 'ollama' and not args['model']:
        p.error('--model is required for Ollama; use an installed model tag')
    try:
        if command == 'ask':
            args['query'] = args.pop('question')
            print(json.dumps(ask(**args), indent=2))
        else:
            print(json.dumps(evaluate(**args), indent=2))
    except (ValueError, OSError, KeyError) as exc:
        p.exit(1, f'Run failed; no successful evaluation claimed: {exc}\n')

if __name__ == '__main__':
    main()
