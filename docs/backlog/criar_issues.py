#!/usr/bin/env python3
"""Cria automaticamente as labels, milestones e issues do QJRun no GitHub.

Uso:
    set GITHUB_TOKEN=ghp_seu_token_aqui
    python docs/backlog/criar_issues.py --dry-run
    python docs/backlog/criar_issues.py

O token precisa da permissão "repo" (ou "Issues: write" em fine-grained tokens)
no repositório informado em issues.json. O script é idempotente: se já existir
uma issue com o mesmo título, ela é ignorada.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

API_BASE = "https://api.github.com"


def api(method, path, token, payload=None):
    """Faz uma chamada à API REST do GitHub e devolve o JSON da resposta."""
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(API_BASE + path, data=data, method=method)
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("X-GitHub-Api-Version", "2022-11-28")
    request.add_header("User-Agent", "qjrun-backlog-script")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")
        raise RuntimeError(f"{method} {path} falhou ({error.code}): {detail}") from error


def listar_todos(path, token):
    """Lista todas as páginas de um endpoint da API."""
    resultados = []
    pagina = 1
    while True:
        lote = api("GET", f"{path}?per_page=100&page={pagina}", token)
        if not lote:
            break
        resultados.extend(lote)
        if len(lote) < 100:
            break
        pagina += 1
    return resultados


def main():
    parser = argparse.ArgumentParser(description="Importa o backlog do QJRun para o GitHub")
    parser.add_argument("--dry-run", action="store_true", help="Só mostra o que seria criado")
    parser.add_argument("--repo", help="Override do repositório (owner/repo)")
    parser.add_argument("--token", help="Override do token (prefira GITHUB_TOKEN)")
    parser.add_argument(
        "--file",
        default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "issues.json"),
        help="Caminho do arquivo issues.json",
    )
    args = parser.parse_args()

    with open(args.file, encoding="utf-8") as arquivo:
        config = json.load(arquivo)

    repositorio = args.repo or config["repository"]
    token = args.token or os.environ.get("GITHUB_TOKEN", "")
    base = f"/repos/{repositorio}"

    print(f"Repositório: {repositorio}")
    print(f"Labels: {len(config['labels'])} | Milestones: {len(config['milestones'])} | Issues: {len(config['issues'])}")

    if args.dry_run:
        print("\n[DRY RUN] Nada será enviado ao GitHub. Issues que seriam criadas:")
        for issue in config["issues"]:
            print(f"  - {issue['title']} ({issue['milestone']})")
        return 0

    if not token:
        print("ERRO: defina GITHUB_TOKEN antes de executar.", file=sys.stderr)
        return 1

    # 1. Labels
    existentes = {item["name"] for item in listar_todos(f"{base}/labels", token)}
    for label in config["labels"]:
        if label["name"] in existentes:
            print(f"  label já existe: {label['name']}")
            continue
        api("POST", f"{base}/labels", token, label)
        print(f"  label criada: {label['name']}")

    # 2. Milestones (o corpo da issue usa o título; a API exige o número)
    milestones = {item["title"]: item for item in listar_todos(f"{base}/milestones?state=all", token)}
    numeros = {}
    for milestone in config["milestones"]:
        if milestone["title"] in milestones:
            numeros[milestone["title"]] = milestones[milestone["title"]]["number"]
            print(f"  milestone já existe: {milestone['title']}")
            continue
        criado = api("POST", f"{base}/milestones", token, milestone)
        numeros[milestone["title"]] = criado["number"]
        print(f"  milestone criada: {milestone['title']}")

    # 3. Issues
    titulos = {item["title"] for item in listar_todos(f"{base}/issues?state=all", token)}
    criadas = 0
    ignoradas = 0
    for issue in config["issues"]:
        if issue["title"] in titulos:
            print(f"  issue já existe: {issue['title']}")
            ignoradas += 1
            continue
        payload = {
            "title": issue["title"],
            "body": issue["body"],
            "labels": issue["labels"],
            "milestone": numeros[issue["milestone"]],
        }
        api("POST", f"{base}/issues", token, payload)
        print(f"  issue criada: {issue['title']}")
        criadas += 1

    print(f"\nConcluído: {criadas} criadas, {ignoradas} já existentes.")
    print("Agora configure as colunas do GitHub Projects conforme docs/backlog/README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
