# Copyright (c) 2026 Daniel Patejdl
# SPDX-License-Identifier: MIT

import os
import platform
import textwrap

import dearpygui.dearpygui as dpg
import DearPyGui_DragAndDrop as dpg_dnd

from base64encoder import Base64Codec
from hash import Hash, HashType


def drop_callback(data, keys):
    if not isinstance(data, list) or not data:
        return
    file_path = data[0]
    if os.path.isfile(file_path):
        filename = os.path.basename(file_path)
        try:
            with open(file_path, "rb") as f:
                file_bytes = f.read()

            set_wrapped_value("CRC32", Hash.get(HashType.CRC32, file_bytes), 52)
            set_wrapped_value("MD5", Hash.get(HashType.MD5, file_bytes), 52)
            set_wrapped_value("SHA1", Hash.get(HashType.SHA1, file_bytes), 52)
            set_wrapped_value("SHA256", Hash.get(HashType.SHA256, file_bytes), 52)
            set_wrapped_value("SHA512", Hash.get(HashType.SHA512, file_bytes), 52)
            set_wrapped_value("SHA3-256", Hash.get(HashType.SHA3_256, file_bytes), 52)
            set_wrapped_value("SHA3-512", Hash.get(HashType.SHA3_512, file_bytes), 52)

            b64_string = Base64Codec.encode(file_bytes).decode("utf-8")
            formatted_b64 = "\n".join(b64_string[i : i + 76] for i in range(0, len(b64_string), 76))
            dpg.set_value("Base64", formatted_b64)
        except Exception as ex:
            error_msg = f"❌ Error processing '{filename}':\n{type(ex).__name__}: {ex}"
            dpg.set_value("Base64", error_msg)
            print(f"Error processing file: {ex}")


def copy_full(sender, app_data, user_data):
    """Copy the ENTIRE field (used by button + right-click menus)"""
    tag = user_data
    value = dpg.get_value(tag)
    if value:
        clean_text = value.replace("\n", "").strip()
        dpg.set_clipboard_text(clean_text)
        print(f"✓ Copied full field ({len(clean_text)} chars) from {tag}")


def copy_partial(tag: str):
    """Copy ONLY the currently selected text (used by Ctrl+C)"""
    if not dpg.does_item_exist(tag):
        return
    value = dpg.get_value(tag)
    if not value:
        return

    config = dpg.get_item_configuration(tag)
    was_readonly = config.get("readonly", True)

    try:
        if was_readonly:
            dpg.configure_item(tag, readonly=False)
        for _ in range(4):
            dpg.split_frame()
        raw = dpg.get_clipboard_text()
        if raw:
            clean_text = raw.replace("\n", "").strip()
            if clean_text:
                dpg.set_clipboard_text(clean_text)
                print(f"✓ Copied partial selection ({len(clean_text)} chars) from {tag}")
                return
    finally:
        if was_readonly:
            dpg.configure_item(tag, readonly=True)

    # Fallback
    clean_text = value.replace("\n", "").strip()
    dpg.set_clipboard_text(clean_text)
    print(f"✓ Fallback: copied full field from {tag}")


def copy_callback():
    copy_full(None, None, "Base64")  # button always copies full Base64


def clear_callback():
    dpg.set_value("CRC32", "-")
    dpg.set_value("MD5", "-")
    dpg.set_value("SHA1", "-")
    dpg.set_value("SHA256", "-")
    dpg.set_value("SHA512", "-")
    dpg.set_value("SHA3-256", "-")
    dpg.set_value("SHA3-512", "-")
    dpg.set_value("Base64", "-")


def keyboard_handler(sender, app_data):
    """Ctrl+C on any field → copy only selected text"""
    if (
        dpg.is_key_down(dpg.mvKey_LControl) or dpg.is_key_down(dpg.mvKey_RControl)
    ) and app_data == dpg.mvKey_C:
        fields = ["CRC32", "MD5", "SHA1", "SHA256", "SHA512", "SHA3-256", "SHA3-512", "Base64"]
        for tag in fields:
            if dpg.is_item_focused(tag):
                copy_partial(tag)
                return


def set_wrapped_value(tag: str, value, char_width: int = 52):
    """Safely set any value with soft wrapping for display only"""
    if value is None or value == "":
        text = "-"
    else:
        text = str(value)
    if text == "-" or not text:
        dpg.set_value(tag, text)
        return
    wrapped = textwrap.fill(
        text,
        width=char_width,
        break_long_words=True,
        replace_whitespace=False,
        drop_whitespace=False,
    )
    dpg.set_value(tag, wrapped)


# Helper – outside the window context
def create_hash_field(label: str, tag: str, height: int = 70):
    dpg.add_text(f"{label}:", wrap=0)
    dpg.add_input_text(
        tag=tag,
        default_value="-",
        multiline=True,
        readonly=True,
        width=368,
        height=height,
        tab_input=True,
        auto_select_all=True,
        no_horizontal_scroll=True,
    )
    # Right-click context menu
    with dpg.popup(tag, mousebutton=dpg.mvMouseButton_Right):
        dpg.add_menu_item(label="Copy text field content", callback=copy_full, user_data=tag)
    dpg.add_spacer(height=8)


def main():
    dpg.create_context()
    dpg_dnd.initialize()

    # Modern font setup
    modern_font = None
    with dpg.font_registry():
        font_size = 17
        font_candidates = ["Inter-Regular.ttf"]
        if os.name == "nt":  # Windows
            font_candidates.extend(
                ["C:\\Windows\\Fonts\\segoeui.ttf", "C:\\Windows\\Fonts\\calibri.ttf"]
            )
        elif platform.system() == "Darwin":  # macOS
            font_candidates.extend(
                ["/System/Library/Fonts/SF-Pro.ttf", "/System/Library/Fonts/Helvetica.ttc"]
            )
        else:  # Linux
            font_candidates.extend(
                [
                    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                    "/usr/share/fonts/TTF/DejaVuSans.ttf",
                ]
            )
        for font_path in font_candidates:
            if os.path.exists(font_path):
                try:
                    modern_font = dpg.add_font(font_path, font_size)
                    break
                except Exception:
                    continue
        if modern_font is None:
            print("⚠️ No modern font found - using DearPyGui default")

    # UI
    with dpg.window(
        tag="main",
        width=420,
        height=940,
        pos=[0, 0],
        no_resize=True,
        no_move=True,
        no_close=True,
        no_collapse=True,
        no_title_bar=True,
    ):
        create_hash_field("CRC32", "CRC32")
        create_hash_field("MD5", "MD5")
        create_hash_field("SHA1", "SHA1")
        create_hash_field("SHA256", "SHA256")
        create_hash_field("SHA512", "SHA512")
        create_hash_field("SHA3-256", "SHA3-256")
        create_hash_field("SHA3-512", "SHA3-512")

        dpg.add_spacer(height=12)

        # Base64
        dpg.add_text("Base 64:", wrap=0)
        dpg.add_input_text(
            tag="Base64",
            multiline=True,
            readonly=True,
            height=300,
            width=368,
            default_value="",
            tab_input=True,
            auto_select_all=True,
            no_horizontal_scroll=True,
        )
        # Right-click context menu for Base64
        with dpg.popup("Base64", mousebutton=dpg.mvMouseButton_Right):
            dpg.add_menu_item(
                label="Copy text field content", callback=copy_full, user_data="Base64"
            )

        with dpg.group(horizontal=True):
            dpg.add_button(label="Copy Base64 to Clipboard", callback=copy_callback, tag="btn_copy")
            dpg.add_button(label="Clear", callback=clear_callback, tag="btn_clear")

    dpg.set_primary_window("main", True)

    dpg.create_viewport(title="Encoder", width=400, height=1220, resizable=False)
    dpg.setup_dearpygui()
    dpg_dnd.set_drop(drop_callback)
    dpg_dnd.set_drop_effect(dpg_dnd.DROPEFFECT.COPY)

    with dpg.handler_registry():
        dpg.add_key_press_handler(callback=keyboard_handler)

    # Apply modern font
    if modern_font is not None:
        dpg.bind_font(modern_font)
        dpg.bind_item_font("btn_copy", modern_font)
        dpg.bind_item_font("btn_clear", modern_font)
        dpg.bind_item_font("Base64", modern_font)

    dpg.show_viewport()
    dpg.start_dearpygui()
    dpg.destroy_context()


if __name__ == "__main__":
    main()
