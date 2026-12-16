Language: [বাংলায় পড়ুন](README.md) | **English**

# Tools

[Entry-point tests](../tests/test_tool_entrypoints.py) · [Home](../README.en.md) · [Course index](../en/course/README.md)

During migration these five new entry points run the retained `scripts/` implementations; originals remain for old guides and regression tests. None runs Packet Tracer. See `--help` for arguments and limitations.

- [Subnet calculator](subnet_calculator.py): `python3 tools/subnet_calculator.py 192.168.1.65/26`
- [IOS config generator](ios_config_generator.py): `python3 tools/ios_config_generator.py --list`; review generated configs before applying them.
- [Quiz trainer](quiz_trainer.py): `python3 tools/quiz_trainer.py --list`; it still reads quizzes from older lessons.
- [Lab writer](lab_writer.py): `python3 tools/lab_writer.py --help`; it writes legacy-path templates, not v2 lessons.
- [Capstone config generator](capstone_config_generator.py): `python3 tools/capstone_config_generator.py --check`; it still uses the original capstone paths.
- [Course doctor](repo_doctor.py): `python3 tools/repo_doctor.py`; checks mirrors, toggles and local links, not full content parity.
