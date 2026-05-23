import tree_sitter_javascript as tsjs
import tree_sitter_typescript as tsts
from tree_sitter import Language, Parser

JS_LANG = Language(tsjs.language())
TS_LANG = Language(tsts.language_typescript())
TSX_LANG = Language(tsts.language_tsx())

CHUNK_NODE_TYPES = {
    'function_declaration',
    'arrow_function',
    'method_definition',
    'class_declaration',
}

SUPPORTED_EXTENSIONS = {'.js', '.jsx', '.ts', '.tsx'}
SKIP_DIRS = {'node_modules', 'dist', 'build', '.git'}

def walk_tree(node):
    yield node
    for child in node.children:
        yield from walk_tree(child)

def get_language_for_extension(ext: str):
    if ext in ['.js', '.jsx']:
        return JS_LANG
    elif ext == '.ts':
        return TS_LANG
    elif ext == '.tsx':
        return TSX_LANG
    return JS_LANG

def chunk_file(file_path: str, source: str, ext: str) -> list[dict]:
    lang = get_language_for_extension(ext)
    parser = Parser(lang)
    tree = parser.parse(source.encode('utf-8'))
    chunks = []
    
    for node in walk_tree(tree.root_node):
        if node.type in CHUNK_NODE_TYPES:
            chunk_text = source[node.start_byte:node.end_byte]
            chunks.append({
                'text': chunk_text,
                'start_line': node.start_point[0] + 1,
                'end_line': node.end_point[0] + 1,
                'node_type': node.type,
                'node': node
            })
            
    return chunks
