PHONY: run dev init apibash

api-bash:
	docker compose run --entrypoint '/usr/bin/env bash' api
run:
	docker compose -f compose.yaml up -d
dev: 
	docker compose -f compose.yaml -f compose.dev.yaml up -d
init:
	docker compose run --rm --entrypoint '/usr/bin/env bash' api -c 'wrdz init'

