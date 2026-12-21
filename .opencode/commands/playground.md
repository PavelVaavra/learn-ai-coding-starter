---
description: Start the SlopLang web playground server
---

Start the SlopLang playground server from `playground/server.py`, using port
`$ARGUMENTS` (default `8080` if no port argument was given).

Before starting it, check whether port 8080 is already in use:

!`lsof -i :8080 -sTCP:LISTEN`

If a previous playground server is already listening on that port, stop it first.
Then run `uv run playground/server.py 8080` in the background and report the URL
it prints when it is ready.
