# DSA revision vault

In Obsidian, choose **Open folder as vault**, select the **DSA Notes** folder inside your checkout, and open **Start Here**. The vault's Markdown files are tracked in Git. Use **Review Progress** to check off problems and record where to resume. Write study notes in **Revision Notes** or in Markdown notes you create. Commit those edits when you want your progress to travel with the repository.

Each problem note includes the statement where the repository has one and the original C++, Java, or Python submissions in syntax-highlighted blocks. Multiple attempts appear together in filename order with numeric sorting. The repository's folders supply the classification and its README supplies the LeetCode topics. Some statements link to images hosted by the problem provider.

## Refresh after adding submissions

From the repository root in PowerShell, set up the Python environment once.

```powershell
python -m venv .vault-venv
& .vault-venv/Scripts/python -m pip install -r tools/vault-requirements.txt
```

Run the export whenever submissions change.

```powershell
& .vault-venv/Scripts/python tools/export_vault.py
```

The exporter reads the working tree, including new files that Git does not ignore. A new submission updates its existing problem note. A new problem gets a note in the matching folder and an unchecked item at the end of **Review Progress**. Existing checkmarks and resume notes carry forward. Generated pages flag manual edits before applying updates. Old notes and checklist entries stay in the vault if their source folder is renamed or removed, so you can keep or delete that history yourself.
