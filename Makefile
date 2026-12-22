.PHONY: verify test grade grade-strict check-handwritten cert-drill flashcards books books-student books-teacher workbooks audiobooks student-audio verify-courses course-reports clean

verify:
	python3 tools/verify.py --full

test:
	python3 tools/verify.py --tests

grade:
	python3 tools/grade.py

grade-strict:
	python3 tools/grade.py --strict

check-handwritten:
	python3 tools/check_handwritten.py --all

cert-drill:
	python3 tools/cert_drill.py --list

flashcards:
	python3 tools/flashcard_drill.py --summary

books:
	python3 tools/build_books.py --all --edition both

books-student:
	python3 tools/build_books.py --all --edition student

books-teacher:
	python3 tools/build_books.py --all --edition teacher

workbooks:
	python3 tools/build_books.py --workbooks

audiobooks:
	python3 tools/build_audiobooks.py --dry-run

student-audio:
	python3 tools/build_student_audio.py --dry-run

verify-courses:
	python3 tools/verify_course_coverage.py --all --strict

course-reports:
	python3 tools/verify_course_coverage.py --all --strict --generate-reports

clean:
	rm -rf dist/ _book/ .quarto/ **/__pycache__/
