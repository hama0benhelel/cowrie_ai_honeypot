from src.cowrie.shell.claude_backend import get_ai_response

print(get_ai_response("ps aux"))
print("---")
print(get_ai_response("cat /etc/passwd"))
