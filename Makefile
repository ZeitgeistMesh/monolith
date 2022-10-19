run:
	docker-compose -f docker/docker-compose.prod.yml --env-file=stack.env up -d

build:
	docker-compose -f docker/docker-compose.prod.yml --env-file=stack.env build

stop:
	docker-compose -f docker/docker-compose.prod.yml --env-file=stack.env down

log:
	docker-compose -f docker/docker-compose.prod.yml --env-file=stack.env logs -f

run-infra:
	docker-compose -f docker/docker-compose.infra.yml --env-file=stack.env up -d

stop-infra:
	docker-compose -f docker/docker-compose.infra.yml --env-file=stack.env down

log-infra:
	docker-compose -f docker/docker-compose.infra.yml --env-file=stack.env logs -f