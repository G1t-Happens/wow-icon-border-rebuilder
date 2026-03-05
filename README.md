# Wow Icon Border Rebuilder

**Automatically sets new borders on World of Warcraft icons using Python.**

---

## 📁 Folder Structure
```text
├── ICONS/ # Place your original icons here (PNG, JPG, JPEG, TGA, BMP)
├── Border.png # The border image to overlay on all icons
├── Mask.png # The mask used to preserve inner icon shape/structure
├── ICONS_REBUILD/ # Output folder (auto-created)
├── script.py # The Python processing script
```

---

## ⚡ Usage

1. Place all your **original icons** in the `ICONS/` folder.
2. Make sure `Border.png` is in the root folder – this is the border overlay applied to each icon.
3. Make sure `Mask.png` is in the root folder – this controls the alpha/mask for each icon.
4. Run the script: 
```bash
python add_border.py
```
5. The processed icons will be saved to ICONS_REBUILD/ with the new borders, trimmed edges, and final 128×128 size.


## 📌 Notes

- You can adjust the following parameters in the script to fit different icon sizes or preferences:
    - `FINAL_SIZE` – final icon size (default 128×128)
    - `INSET` – padding between icon and border
    - `HALO_THRESHOLD` – alpha threshold to remove faint halo pixels
    - `TRIM_THRESHOLD` – alpha threshold for final trimming

- The script automatically skips unsupported file types.
- Errors for individual icons are logged, but the processing continues for the rest of the batch.

## 🔥 Example


<table>
  <tr>
    <td align="center">
      <img src="example/6BF_Retched_Blackrock_default.png" width="64" height="64" alt="Original Icon"><br>
      <strong>Original Icon</strong><br>
      Before processing
    </td>
    <td align="center">
      <img src="example/6BF_Retched_Blackrock_rebuild.png" width="64" height="64" alt="Rebuilt Icon"><br>
      <strong>Rebuilt Icon</strong><br>
      After trimming, masking, halo removal and border overlay
    </td>
  </tr>
</table>