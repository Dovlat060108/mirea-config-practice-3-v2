test:
	PYTHONPATH=src python3 -B -m unittest discover -s tests -v

build:
	PYTHONPATH=src python3 -B -c "import assembler, isa"
