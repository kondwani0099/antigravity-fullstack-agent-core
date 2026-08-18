# TASKS.md — Project Task Matrix

This document tracks active, planned, and completed tasks for **Antigravity Full-Stack Agent Core (AFAC)**. AI agents must update this document as work progresses.

---

## ⏳ In Progress

- [ ] Verify AFAC core Operating System tools and sub-agent setup (`python scripts/verify.py`)

---

## 📋 Planned

- [ ] Configure project target repository stack settings in `.agents/config.json`
- [ ] Implement target domain models and FastAPI routers for target application
- [ ] Build target Vue 3 frontend components and Pinia state stores
- [ ] Perform end-to-end browser verification via `browser-tester` sub-agent

---

## ✅ Completed

- [x] Establish AFAC core repository specification (Sections 1-39)
- [x] Create core project policy in `AGENTS.md`
- [x] Define engineering conventions in `INSTRUCTIONS.md`
- [x] Document system architecture in `ARCHITECTURE.md`
- [x] Define mandatory security policy in `SECURITY.md`
- [x] Setup 8 specialized L9 sub-agent personas in `.agents/agents/`
- [x] Setup 8 reusable domain skills in `.agents/skills/`
- [x] Configure Model Context Protocol (MCP) integrations in `.agents/mcp_config.json`
- [x] Implement stack analyzer and verification runners in `scripts/`
- [x] Establish documentation directory layout (`docs/`) and workflow examples (`examples/`)
