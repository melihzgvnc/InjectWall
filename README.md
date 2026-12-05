# inject-wall

A testing ground for evaluating prompt injection defenses in LLM-powered agents.

## Overview

This project uses [AgentDojo](https://github.com/ethz-spylab/agentdojo) to test how well various language models resist prompt injection attacks. The goal is to understand which models and defensive patterns can safely handle untrusted inputs in agentic workflows.

## What it does

- Tests local LLM instances (2B and 7B parameter models) for injection vulnerability
- Evaluates structured output parsing and tool-calling behavior under adversarial conditions
- Provides a framework for comparing different models' robustness

## Architecture

Models are served locally via vLLM across two devices on the same Tailscale network:

- **Mac device**: Hosts the larger 7B Mistral model (privileged model with broader access)
- **Windows device**: Hosts the smaller 2B Qwen model in a containerized Docker environment (quarantined model for untrusted operations)

## Dependencies

- **agentdojo**: Framework for testing agent security
- **fastapi**: API framework for potential service deployment
- **openai**: Client library for local LLM inference servers

---

_Project is under active development._
