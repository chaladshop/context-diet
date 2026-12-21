# context-diet

**Zero-Dependency Repo Token-Budget Analyzer & .claudeignore/.cursorignore Optimizer + stdio MCP Server**

Cut Claude Code and Cursor token waste by up to 60%. Scan any codebase locally to rank token-hog folders/files, calculate context-window usage %, and auto-generate clean .claudeignore / .cursorignore files.

## Install Agent Skill
```bash
npx skills add chaladshop/context-diet --skill context-diet
```

## Quick Start (Zero External Python Dependencies)
```bash
python3 context_diet.py scan . --context-window 200000
python3 context_diet.py suggest-ignore . --write .claudeignore
```

## Run as stdio MCP Server
```bash
python3 context_diet.py mcp
```

## Pro Pack & Full Suite
- 🚀 Use code **`LAUNCH20`** at Stripe Checkout for **20% OFF**!
- **context-diet Pro Optimizer Pack ($19):** https://buy.stripe.com/dRm6oG42Vbm8gD04yccjS09
- **All-Access 9-Tool Bundle ($39):** https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02
- **Chaladshop AI Tools Hub:** https://www.chaladshop.store
