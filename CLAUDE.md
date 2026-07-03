# CLAUDE.md


---

## ⚠️ 必須: グローバルMCPルールの確認

**重要**: Claude Code起動時、プロジェクト作業開始前に、必ず以下のグローバルルールを読み込んでください。

### グローバルルールの読み込み手順

1. **MCP設定ルールの確認**
   ```javascript
   mcp__memory__search_nodes({ query: "[グローバル] MCP設定ルール" })
   ```

2. **Memory MCP使い方の確認**
   ```javascript
   mcp__memory__search_nodes({ query: "[グローバル] Memory MCP使い方" })
   ```

3. **Graphiti MCP使い方の確認**
   ```javascript
   mcp__memory__search_nodes({ query: "[グローバル] Graphiti MCP使い方" })
   ```

### MCP設定ファイルの検証

このプロジェクトのMCP設定を確認:

- ✅ .mcp.jsonが存在する場合、環境変数`MEMORY_FILE_PATH`が設定されているか確認
- ✅ Memory MCPストレージパス: `/Users/kinya/Desktop/claude/.mcp-data/memory.json`
- ✅ Graphiti MCPは必要に応じてプロジェクト固有のGROUP_IDを使用

**これらのルールを守らないとデータ分離問題が発生します。**

---

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Environment

This is a Discord bot project built with Python using the discord.py library.

### Setup
1. Create and activate virtual environment:
   ```bash
   python3 -m venv discord_bot_env
   source discord_bot_env/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Copy `.env.example` to `.env` (if it exists)
   - Add your Discord bot token to the `.env` file

### Running the Bot
```bash
source discord_bot_env/bin/activate
python discord_bot.py
```

## Architecture

The bot is structured as a single-file Discord client that responds to messages in both text channels and threads with "こんにちは". Key architectural elements:

- **Event-driven design**: Uses discord.py's `@client.event` decorators for `on_ready`, `on_message`, and `on_error`
- **Comprehensive logging**: Dual output to both `discord_bot.log` file and console with structured format
- **Bot safety mechanisms**: Prevents infinite loops by ignoring messages from itself and other bots
- **Environment validation**: Startup validation ensures Discord token is present before attempting connection
- **Channel flexibility**: Responds in both `discord.TextChannel` and `discord.Thread` instances

### Core Components
- `discord_bot.py`: Single main file containing all bot logic and event handlers
- Logging system writes to both file and stdout with detailed message tracking
- Required privileged intent: `message_content = True` for reading message contents

## Common Development Commands

### Local Development
```bash
# Setup and run
python3 -m venv discord_bot_env
source discord_bot_env/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your Discord token
python discord_bot.py

# View logs in real-time
tail -f discord_bot.log
```

### Docker Development
```bash
# Quick start
docker-compose up -d

# View logs
docker-compose logs -f

# Rebuild after code changes
docker-compose down && docker-compose up --build -d

# Access running container
docker-compose exec discord-bot /bin/bash
```

## Environment Variables
- `DISCORD_BOT_TOKEN`: Required Discord bot token for authentication

## Docker Environment

This project supports Docker deployment for easy containerization and deployment.

### Docker Setup
1. Copy environment variables:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` file and add your Discord bot token:
   ```
   DISCORD_BOT_TOKEN=your_actual_discord_bot_token
   ```

### Running with Docker Compose
```bash
# Build and start the bot
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the bot
docker-compose down
```

### Running with Docker (manual)
```bash
# Build the image
docker build -t discord-bot .

# Run the container
docker run -d --name discord-bot --env-file .env discord-bot
```

### Docker Files
- `Dockerfile`: Container definition using Python 3.11 slim base image
- `docker-compose.yml`: Service orchestration configuration
- `.dockerignore`: Files excluded from Docker build context