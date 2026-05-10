from src.lexer import tokenize, LexerError

source = """
x=3;
y=4.5*x+2;

"""

print(f"{'TYPE':<15} {'VALEUR':<20} {'POSITION'}")
print("-" * 45)

try:
    for token in tokenize(source):
        pos = f"{token.line}:{token.column}"
        print(f"{token.type.name:<15} {token.value!r:<20} {pos}")
except LexerError as e:
    print(f"\n❌ {e}")




# x=20;
# y=9.5;
# if x > y {
#     print("x est plus grand que y");
# } else {
#     print("x est plus petit ou égal à y");
# }


#pour tester les erreurs lexicales
#x = 10 @ 5;