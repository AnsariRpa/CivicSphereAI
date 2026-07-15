from app.adk.context.shared_context import SharedContext


_context = SharedContext()


def get_context() -> SharedContext:
    return _context


def reset_context():
    global _context
    _context = SharedContext()