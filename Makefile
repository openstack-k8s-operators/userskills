SKILLSAW_VERSION := 0.18.0

.PHONY: badge
badge:
	uvx skillsaw==$(SKILLSAW_VERSION) badge

.PHONY: lint lint-fix
lint: badge
	uvx skillsaw==$(SKILLSAW_VERSION) --strict

lint-fix:
	uvx skillsaw==$(SKILLSAW_VERSION) fix
