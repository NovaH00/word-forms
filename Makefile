.PHONY: build clean

# Build target: checks for uv, then runs build.py
build:
	@command -v uv >/dev/null 2>&1 || { \
		echo "Error: uv is not installed. Please install it first (e.g., pip install uv)."; \
		exit 1; \
	}
	@uv run build.py

# Clean target: remove build artifacts
clean:
	@rm -rf build
	@rm -rf dist
	@rm -f *.spec
	@echo "Cleaned build artifacts."