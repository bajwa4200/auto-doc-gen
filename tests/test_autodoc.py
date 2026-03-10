from autodoc.core import doc_module

def test_doc_function():
    src = "def foo():\n    \"\"\"bar\"\"\"\n    pass\n"
    md = doc_module(src)
    assert "foo" in md and "bar" in md
