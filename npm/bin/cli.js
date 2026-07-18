#!/usr/bin/env node
/* agentic-guard-mcp v0.0.1 — name reservation stub */

const VERSION = "0.0.1";

const args = process.argv.slice(2);
if (args[0] === "--version" || args[0] === "-V") {
  console.log(VERSION);
  process.exit(0);
}

console.log(`agentic-guard-mcp v${VERSION}

Static security analysis for MCP servers and AI-agent workspace configurations.

This is a pre-release stub. v0.1 will ship:
  * Tool-description injection linting
  * Capability-mismatch analysis
  * Taint-based exfiltration-path detection

Follow development: https://github.com/sanjaybk7/agentic-guard-mcp
`);
