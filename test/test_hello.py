from hello import build_prompt, read_document


def test_read_document(tmp_path):
    # Create a temporary text file
    file = tmp_path / "sample.txt"
    file.write_text("Hello, this is a test document.", encoding="utf-8")

    # Call our actual function
    content = read_document(file)

    # Verify the content
    assert content == "Hello, this is a test document."


def test_build_prompt():
    document = "Python is a programming language."
    question = "What is Python?"

    prompt = build_prompt(document, question)

    assert document in prompt
    assert question in prompt
    assert "Answer only using information from the document" in prompt