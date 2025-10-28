.PHONY: install-dependencies
install-dependencies:
	pip install -r requirements.txt

.PHONY: start
start:
	python3 ByItsuki-navigateur/interface/page/principal/principal.py
