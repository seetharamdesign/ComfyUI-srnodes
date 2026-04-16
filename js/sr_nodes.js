import { app } from "../../../scripts/app.js";

/**
 * ComfyUI-srnodes - JSON Loader Extension
 * Adds an "Upload" button and "Smart Search" dropdown to the SRLoadJsonAsString node.
 */

app.registerExtension({
	name: "SRNodes.LoadJson",
	async beforeRegisterNodeDef(nodeType, nodeData, app) {
		if (nodeData.name === "SRLoadJsonAsString") {
			// Extend onNodeCreated to add our custom button
			const onNodeCreated = nodeType.prototype.onNodeCreated;
			nodeType.prototype.onNodeCreated = function () {
				const r = onNodeCreated ? onNodeCreated.apply(this, arguments) : undefined;

				// Find the widgets
				const fileWidget = this.widgets.find((w) => w.name === "json_file");
				const contentWidget = this.widgets.find((w) => w.name === "json_content");
				const queryWidget = this.widgets.find((w) => w.name === "search_query");
				
				if (contentWidget) {
					contentWidget.inputEl.rows = 8;
				}

				// Helper to update the items dropdown
				const updateItemsDropdown = () => {
					if (!contentWidget || !itemsDropdown) return;
					try {
						const data = JSON.parse(contentWidget.value);
						let names = [];
						if (Array.isArray(data)) {
							names = data.map(item => item.name).filter(Boolean);
						} else if (data && typeof data === 'object') {
							const items = data.items || [data];
							if (Array.isArray(items)) {
								names = items.map(item => item.name).filter(Boolean);
							}
						}
						itemsDropdown.options.values = ["-- Select to add --", ...names];
						itemsDropdown.value = "-- Select to add --";
					} catch (e) {
						itemsDropdown.options.values = ["-- No valid JSON --"];
						itemsDropdown.value = "-- No valid JSON --";
					}
				};

				// Add a non-input combo widget for selection
				const itemsDropdown = this.addWidget("combo", "Select Items", "-- Load JSON first --", (value) => {
					if (value && value !== "-- Select to add --" && !value.startsWith("--")) {
						let current = queryWidget.value.trim();
						if (current) {
							const terms = current.split(",").map(t => t.trim()).filter(Boolean);
							if (!terms.includes(value)) {
								queryWidget.value = terms.concat(value).join(", ");
							}
						} else {
							queryWidget.value = value;
						}
						
						if (queryWidget.inputEl) {
							queryWidget.inputEl.value = queryWidget.value;
						}
						
						// Trigger callback and UI refresh
						if (queryWidget.callback) {
							queryWidget.callback(queryWidget.value);
						}
						this.setDirtyCanvas(true);
						// Reset dropdown to placeholder
						itemsDropdown.value = "-- Select to add --";
					}
				}, { values: ["-- Load JSON first --"] });

				// Add a button widget to upload and populate
				this.addWidget("button", "📁 Upload & Preview", "upload", () => {
					const input = document.createElement("input");
					input.type = "file";
					input.accept = ".json";
					
					input.onchange = async () => {
						if (input.files.length > 0) {
							const file = input.files[0];
							
							const reader = new FileReader();
							reader.onload = (e) => {
								if (contentWidget) {
									contentWidget.value = e.target.result;
									if (contentWidget.inputEl) {
										contentWidget.inputEl.value = e.target.result;
									}
									updateItemsDropdown();
								}
							};
							reader.readAsText(file);

							const formData = new FormData();
							formData.append("image", file);
							formData.append("overwrite", "true");

							try {
								const resp = await fetch("/upload/image", {
									method: "POST",
									body: formData,
								});

								if (resp.status === 200) {
									const data = await resp.json();
									let path = data.name;
									if (data.subfolder) {
										path = data.subfolder + "/" + path;
									}
									fileWidget.value = path;
									if (fileWidget.callback) fileWidget.callback(path);
								}
							} catch (error) {
								console.error("Upload error:", error);
							}
						}
					};
					input.click();
				});

				// Add a "Refresh" button to pull from the current path
				this.addWidget("button", "🔄 Refresh Preview from Path", "refresh", async () => {
					const path = fileWidget.value;
					if (!path) return;

					try {
						const resp = await fetch(`/view?filename=${encodeURIComponent(path)}&type=input`);
						if (resp.status === 200) {
							const text = await resp.text();
							if (contentWidget) {
								contentWidget.value = text;
								if (contentWidget.inputEl) {
									contentWidget.inputEl.value = text;
								}
								updateItemsDropdown(); // Update list after refresh
							}
						}
					} catch (error) {
						console.error("Refresh error:", error);
					}
				});

				// Reorder widgets for better UI
				// Current: [file, content, search, output_mode, pretty, items, upload, refresh]
				// Target: [file, upload, refresh, items, content, search, output_mode, pretty]
				const refreshBtn = this.widgets.pop();
				const uploadBtn = this.widgets.pop();
				const selectWidget = this.widgets.pop();
				
				const fileIdx = this.widgets.indexOf(fileWidget);
				this.widgets.splice(fileIdx + 1, 0, uploadBtn, refreshBtn, selectWidget);

				return r;
			};
		}
	},
});
