from my_analyzer import LexicalAnalyzer

if __name__ == "__main__":
    # código fonte de teste
    source_code = """
    var x : integer;
    x = 'abc';
    if (x >=== 5) {
        x = x + 1;
    } else {
        x = x - 1;
    }
    """

    import io
    file = io.StringIO(source_code)

    lexer = LexicalAnalyzer(file)
    tokens = lexer.run()
    print("Tokens gerados:")
    for t in tokens:
        print(t)
