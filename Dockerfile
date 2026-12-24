# SPDX-License-Identifier: AGPL-3.0-only
# Runs the SAHANU MCP server over stdio. Used by directories that build servers from source, such as Glama.
FROM python:3.13-slim
WORKDIR /src
COPY . .
RUN pip install --no-cache-dir ".[mcp]" && useradd --create-home sahanu
USER sahanu
WORKDIR /home/sahanu
ENTRYPOINT ["sahanu", "mcp"]
