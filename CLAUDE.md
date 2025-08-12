# CLAUDE.md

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

The bot is structured as a simple Discord client that:
- Listens for messages in Discord threads
- Responds with "こんにちは" to any non-bot message in threads
- Implements safety checks to prevent infinite loops with other bots

### Core Components
- `discord_bot.py`: Main bot file with event handlers
- Bot safety: Ignores messages from itself and other bots to prevent loops
- Environment variable management through python-dotenv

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