def get_name(node, source: str) -> str:
    if node.type == 'function_declaration' or node.type == 'class_declaration':
        for child in node.children:
            if child.type == 'identifier':
                return source[child.start_byte:child.end_byte]
    elif node.type == 'arrow_function':
        parent = node.parent
        if parent and parent.type == 'variable_declarator':
            for child in parent.children:
                if child.type == 'identifier':
                    return source[child.start_byte:child.end_byte]
    elif node.type == 'method_definition':
        for child in node.children:
            if child.type == 'property_identifier':
                return source[child.start_byte:child.end_byte]
    return "anonymous"

def get_params(node, source: str) -> list[str]:
    params = []
    for child in node.children:
        if child.type == 'formal_parameters':
            for param in child.children:
                if param.type == 'identifier':
                    params.append(source[param.start_byte:param.end_byte])
    return params

def is_react_component(node, source: str) -> bool:
    name = get_name(node, source)
    if name and name[0].isupper():
        def check_jsx(n):
            if n.type in ['jsx_element', 'jsx_self_closing_element']:
                return True
            for c in n.children:
                if check_jsx(c):
                    return True
            return False
        if check_jsx(node):
            return True
    return False

def detect_symbol_type(node, source: str) -> str:
    if node.type in ('function_declaration', 'arrow_function', 'method_definition'):
        params = get_params(node, source)
        if len(params) == 3 and params[2] == 'next':
            return 'middleware'
        if is_react_component(node, source):
            return 'component'
        
        if len(params) >= 2 and params[0] in ['req', 'request'] and params[1] in ['res', 'response']:
            return 'route'
            
    if node.type == 'class_declaration':
        name = get_name(node, source)
        return 'schema' if 'Schema' in name else 'class'
        
    return 'function'

def tag_chunk(chunk: dict, source: str, file_path: str, ext: str) -> dict:
    node = chunk.pop('node')
    symbol_name = get_name(node, source)
    symbol_type = detect_symbol_type(node, source)
    
    chunk['file_path'] = file_path
    chunk['symbol_name'] = symbol_name
    chunk['symbol_type'] = symbol_type
    
    # Simple heuristic for method and path if route
    chunk['method'] = 'GET' if 'get' in symbol_name.lower() else 'POST' if 'post' in symbol_name.lower() else None
    chunk['path'] = None
    
    chunk['language'] = 'javascript' if ext in ['.js', '.jsx'] else 'typescript'
    chunk['is_definition'] = True
    
    return chunk
