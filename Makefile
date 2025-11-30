.PHONY: install run run-backend run-frontend clean

install:
	@echo "Installing backend dependencies..."
	python3.12 -m venv .venv
	.venv/bin/pip install -r backend/requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

run-backend:
	@echo "Starting backend..."
	.venv/bin/uvicorn backend.app.main:app --reload --port 7777

run-frontend:
	@echo "Starting frontend..."
	cd frontend && npm run dev

run:
	@echo "Starting app..."
	./start.sh

clean:
	rm -rf .venv
	rm -rf frontend/node_modules
