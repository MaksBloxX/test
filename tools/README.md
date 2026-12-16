Language: **বাংলা (Default)** | [Switch to English](README.en.md)

# Tools

[প্রধান পাতা](../README.md) · [কোর্স সূচি](../course/README.md)

Migration চলাকালে নিচের পাঁচটি নতুন entry point আগের `scripts/` implementation চালায়; পুরোনো guide ও regression test কাজ রাখতে মূল implementation রাখা হয়েছে। কোনো command Packet Tracer চালায় না। Argument ও সীমা জানতে `--help` দেখুন।

- [Subnet calculator](subnet_calculator.py): `python3 tools/subnet_calculator.py 192.168.1.65/26`
- [IOS config generator](ios_config_generator.py): `python3 tools/ios_config_generator.py --list`; তৈরি config প্রয়োগের আগে যাচাই করুন।
- [Quiz trainer](quiz_trainer.py): `python3 tools/quiz_trainer.py --list`; এটি এখনও পুরোনো পাঠের quiz পড়ে।
- [Lab writer](lab_writer.py): `python3 tools/lab_writer.py --help`; এটি পুরোনো পথের template তৈরি করে, v2 authoring নয়।
- [Capstone config generator](capstone_config_generator.py): `python3 tools/capstone_config_generator.py --check`; এটি এখনও মূল capstone path ব্যবহার করে।
- [Course doctor](repo_doctor.py): `python3 tools/repo_doctor.py`; mirror, toggle ও local link পরীক্ষা করে, পূর্ণ content parity নয়।
