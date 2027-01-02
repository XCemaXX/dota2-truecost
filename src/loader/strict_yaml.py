"""YAML with line numbers. Every value stays text, and a repeated key is an error."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from engine.problems import Loc, Problem


class YMap(dict[str, Any]):
    """A map that knows the line of itself and of each key."""

    loc: Loc
    key_loc: dict[str, Loc]


class YList(list[Any]):
    loc: Loc


def load_yaml(path: Path, root: Path, problems: list[Problem]) -> YMap:
    """The top map of the file. Empty when the file is broken, the reason is in `problems`."""
    file = path.relative_to(root).as_posix()
    empty = YMap()
    empty.loc, empty.key_loc = Loc(file, 1), {}
    try:
        node = yaml.compose(path.read_text(encoding="utf-8"), Loader=yaml.SafeLoader)
    except yaml.MarkedYAMLError as e:
        line = e.problem_mark.line + 1 if e.problem_mark else 1
        problems.append(Problem(f"YAML syntax: {e.problem}; fix this line", Loc(file, line)))
        return empty
    except (yaml.YAMLError, UnicodeDecodeError) as e:
        problems.append(Problem(f"cannot read the file: {e}; fix the encoding", Loc(file, 1)))
        return empty
    if node is None:
        return empty
    if not isinstance(node, yaml.MappingNode):
        problems.append(Problem("the file must be a map 'name: ...'", Loc(file, 1)))
        return empty
    top = _build(node, file, problems)
    assert isinstance(top, YMap)
    return top


def _build(node: yaml.Node, file: str, problems: list[Problem]) -> Any:
    loc = Loc(file, node.start_mark.line + 1)
    if isinstance(node, yaml.SequenceNode):
        items = YList(_build(x, file, problems) for x in node.value)
        items.loc = loc
        return items
    if isinstance(node, yaml.MappingNode):
        out = YMap()
        out.loc, out.key_loc = loc, {}
        for key_node, value_node in node.value:
            key_loc = Loc(file, key_node.start_mark.line + 1)
            key = str(key_node.value)
            if key in out:
                message = f"written twice, first at line {out.key_loc[key].line}; delete one"
                problems.append(Problem(message, key_loc, key=key))
                continue
            out[key] = _build(value_node, file, problems)
            out.key_loc[key] = key_loc
        return out
    # Text keeps patch names such as 7.50 as they are.
    return None if node.tag == "tag:yaml.org,2002:null" else str(node.value)
