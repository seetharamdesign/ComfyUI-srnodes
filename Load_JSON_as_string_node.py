import json
import os
import folder_paths


class SRLoadJsonAsString:
    """
    Loads a JSON file from disk and outputs its contents as a formatted string.
    Supports outputting the full JSON or a specific top-level key.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "json_file": ("STRING", {
                    "default": "",
                    "multiline": False,
                    "placeholder": "Enter path or use Upload button"
                }),
            },
            "optional": {
                "json_content": ("STRING", {
                    "default": "",
                    "multiline": True,
                    "placeholder": "JSON content will appear here after loading..."
                }),
                "search_query": ("STRING", {
                    "default": "",
                    "multiline": False,
                    "placeholder": "(optional) e.g. Khaki, Nike (comma separated)"
                }),
                "output_mode": (["Full Item", "Prompt String"], {"default": "Full Item"}),
                "pretty_print": ("BOOLEAN", {"default": True}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("json_string",)
    FUNCTION = "load_json"
    CATEGORY = "SR Nodes/IO"
    OUTPUT_NODE = False

    def load_json(self, json_file: str, json_content: str = "", search_query: str = "", output_mode: str = "Full Item", pretty_print: bool = True):
        print(f"DEBUG: load_json called with file={json_file}, search={search_query}, mode={output_mode}")
        print(f"DEBUG: json_content length: {len(json_content) if json_content else 0}")
        data = None
        
        # Priority 1: Use the content in the preview/edit block if it's not empty
        if json_content.strip():
            try:
                data = json.loads(json_content)
            except Exception as e:
                raise ValueError(f"[SRLoadJsonAsString] Invalid JSON in preview block: {str(e)}")
        
        # Priority 2: Use the file path
        if data is None and json_file.strip():
            json_file = json_file.strip().strip('"').strip("'")
            if os.path.isabs(json_file) and os.path.isfile(json_file):
                json_file_path = json_file
            else:
                input_dir = folder_paths.get_input_directory()
                potential_path = os.path.join(input_dir, json_file)
                if os.path.isfile(potential_path):
                    json_file_path = potential_path
                else:
                    comfy_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
                    potential_path = os.path.join(comfy_root, json_file)
                    if os.path.isfile(potential_path):
                        json_file_path = potential_path
                    else:
                        raise FileNotFoundError(f"[SRLoadJsonAsString] File not found: {json_file}")

            with open(json_file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

        if data is None:
            return ("",)

        # Smart Search & Filter Logic
        if search_query.strip():
            terms = [t.strip().lower() for t in search_query.split(",") if t.strip()]
            
            # Find the list to search
            items_to_search = []
            if isinstance(data, list):
                items_to_search = data
            elif isinstance(data, dict):
                if "items" in data and isinstance(data["items"], list):
                    items_to_search = data["items"]
                else:
                    items_to_search = [data]
            
            matched_items = []
            for item in items_to_search:
                match_found = False
                if isinstance(item, dict):
                    item_values_str = " ".join([str(v).lower() for v in item.values() if v is not None])
                    if any(term in item_values_str for term in terms):
                        match_found = True
                elif isinstance(item, str):
                    if any(term in item.lower() for term in terms):
                        match_found = True
                
                if match_found:
                    matched_items.append(item)

            if not matched_items:
                return ("",)

            if output_mode == "Full Item":
                # Return the full list (or single object) as JSON string
                indent = 2 if pretty_print else None
                # If only one item, maybe just return the item, but usually a list is safer for "multiple"
                result_data = matched_items[0] if len(matched_items) == 1 else matched_items
                return (json.dumps(result_data, indent=indent, ensure_ascii=False),)
            else:
                # Prompt String extraction mode
                matched_strings = []
                for item in matched_items:
                    if isinstance(item, dict):
                        for k in ["styling prompt", "prompt", "detailed description", "text", "name"]:
                            if k in item and item[k]:
                                matched_strings.append(str(item[k]))
                                break
                        else:
                            matched_strings.append(json.dumps(item, ensure_ascii=False))
                    else:
                        matched_strings.append(str(item))
                return ("\n".join(matched_strings),)

        # Default fallback: return full JSON (pretty-printed)
        indent = 2 if pretty_print else None
        result = json.dumps(data, indent=indent, ensure_ascii=False)
        return (result,)


# ---------------------------------------------------------------------------
# Node registration
# ---------------------------------------------------------------------------

NODE_CLASS_MAPPINGS = {
    "SRLoadJsonAsString": SRLoadJsonAsString,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SRLoadJsonAsString": "Load JSON as String (SR)",
}
