
#!/bin/bash
set -e
echo "🚀 Building Docker image..."
docker build -t prodigy_ai:latest .

echo "🚀 Running Docker Compose..."
docker-compose -f infra/docker-compose.yml up -d

echo "✅ SaaS platform running!"
echo "API: http://localhost:8000"
echo "Dashboard: http://localhost:8501"
