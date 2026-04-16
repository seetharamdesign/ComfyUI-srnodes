# ComfyUI-srnodes 🚀

A powerful and intuitive suite of custom nodes for ComfyUI, specializing in **Smart JSON Data Handling**. This extension allows you to load, preview, edit, and filter JSON datasets directly within your workflow.

## 🌟 Key Features

- **📂 Live JSON Loading**: Pick any `.json` file from your computer and upload it directly to the ComfyUI `input` directory.
- **📝 Real-time Preview & Edit**: View and tweak JSON content inside the node. Edits made in the preview take priority over the file on disk, allowing for rapid experimentation.
- **🔍 Smart Multi-term Search**: Filter large datasets using comma-separated keywords. The node performs a deep search across all values in your JSON objects.
- **⚡ Prompt Extraction**: Automatically extracts the most relevant text fields (like `prompt`, `styling prompt`, or `description`) to feed directly into CLIP Text Encoders.
- **🔄 Dynamic Items Dropdown**: If your JSON contains a list of named items, they appear in a convenient dropdown for quick selection.

## 🛠️ Installation

1. Navigate to your ComfyUI `custom_nodes` folder:
   ```bash
   cd ComfyUI/custom_nodes/
   ```
2. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/ComfyUI-srnodes.git
   ```
3. Restart ComfyUI.

## 📁 Repository Structure

```text
ComfyUI-srnodes/
├── __init__.py           # Node registration
├── Load_JSON_as_string_node.py  # Core logic
├── js/                   # Custom UI & Upload button
│   └── sr_nodes.js
├── example_img_specs.json # Sample dataset for testing
├── LICENSE               # MIT License
└── README.md             # This guide
```

## 📖 Usage

### Load JSON as String (SR)

| Field | Description |
| :--- | :--- |
| **📁 Upload & Preview** | Upload a new JSON file to the input folder and load it. |
| **Select Items** | Select items from a dropdown to add them to your search query. |
| **search_query** | Filter terms (e.g., `Red, Cyberpunk, 4k`). Case-insensitive. |
| **output_mode** | `Full Item` for raw JSON or `Prompt String` for extracted text. |
| **pretty_print** | Toggle formatted vs. compact JSON output. |

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or pull requests to improve the suite.

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more information.
