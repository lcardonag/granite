import functions


def tool_call(tool_req: dict):
    tool_name = tool_req["name"]
    tool_arguments = tool_req["arguments"]
    func = getattr(functions, tool_name)
    tool_response = func(**tool_arguments)
    return tool_response


def to_string(float_list: list, show=3) -> list[str]:
    floats = float_list[:show]
    return [f"{f:.3f}..." for f in floats] + ["..."]
