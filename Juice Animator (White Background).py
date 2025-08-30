import os
import subprocess
import sys
import shutil

# --- SCRIPT CONFIGURATION ---
# You can change these settings
MANIM_QUALITY = "-qk"  # -qk for 4K quality (3840x2160)
MANIM_CACHE_FLAG = "--flush_cache" 
LEAVE_TEMP_FILES = False # If False, all extra files and folders will be deleted.

FONT_FAMILY = "Rubik"
# Manim/Pango accepts weights like: 'ULTRALIGHT', 'LIGHT', 'NORMAL', 'BOLD', 'ULTRABOLD', 'HEAVY'
FONT_WEIGHT = "HEAVY"

# <<< NEW: Color settings for a white background scene
BACKGROUND_COLOR = "#FFFFFF" # Use hex code for white
FONT_COLOR = "#000000"       # Use hex code for black

# --- MANIM SCENE DEFINITION ---
try:
    from manim import *
except ImportError:
    print("Error: Manim library not found. Please make sure Manim is installed correctly.", file=sys.stderr)
    sys.exit(1)

class AnimateLogoWhiteBG(Scene):
    def construct(self):
        # Placeholders are dynamically replaced by the main script
        svg_file_path = "[[SVG_FILE_PATH]]"
        logo_text = "[[LOGO_TEXT]]"
        
        # <<< MODIFIED: Set the background color for the scene
        self.camera.background_color = BACKGROUND_COLOR

        try:
            logo = SVGMobject(svg_file_path).scale(1.5)
        except Exception as e:
            error_message = f"Could not load SVG:\n{os.path.basename(svg_file_path)}"
            # Ensure error text is visible on a white background
            error_text = Text(error_message, color=RED).scale(0.5)
            self.add(error_text)
            print(f"Error loading SVG file '{svg_file_path}': {e}", file=sys.stderr)
            self.wait(2)
            return

        # <<< MODIFIED: Set the font color to be visible on a white background
        name = Text(
            logo_text,
            font=FONT_FAMILY,
            weight=FONT_WEIGHT,
            color=FONT_COLOR
        ).next_to(logo, DOWN, buff=0.5)

        group = VGroup(logo, name).move_to(ORIGIN)

        self.play(DrawBorderThenFill(logo), run_time=3)
        self.play(Write(name), run_time=2)
        self.wait(2)


# --- MAIN EXECUTION LOGIC ---
if __name__ == "__main__":
    try:
        from tqdm import tqdm
    except ImportError:
        print("Error: 'tqdm' library not found. Please install it to see the progress bar.", file=sys.stderr)
        print("Run this command: pip install tqdm", file=sys.stderr)
        sys.exit(1)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    manim_media_dir = os.path.join(script_dir, "media")

    svg_files = [f for f in os.listdir(script_dir) if f.lower().endswith(".svg")]

    if not svg_files:
        print("--- No SVG files found in this folder. ---")
    else:
        print(f"--- Found {len(svg_files)} SVG file(s) to animate. ---")

    for svg_file in tqdm(svg_files, desc="Rendering Animations", unit="file", ncols=100):
        logo_name = os.path.splitext(svg_file)[0].replace("_", " ").replace("-", " ")
        # <<< MODIFIED: Changed output filename to avoid overwriting
        output_filename = f"{os.path.splitext(svg_file)[0]}_white_bg.mp4"

        temp_script_name = f"temp_manim_script_{os.getpid()}.py"
        with open(os.path.abspath(__file__), 'r', encoding='utf-8') as f:
            script_content = f.read()

        temp_script_content = script_content.replace("[[SVG_FILE_PATH]]", os.path.join(script_dir, svg_file).replace("\\", "/"))
        temp_script_content = temp_script_content.replace("[[LOGO_TEXT]]", logo_name)
        
        with open(temp_script_name, 'w', encoding='utf-8') as temp_f:
            temp_f.write(temp_script_content)
        
        # <<< MODIFIED: Renders the new "AnimateLogoWhiteBG" scene
        command = [
            "manim", temp_script_name, "AnimateLogoWhiteBG", MANIM_QUALITY,
            "-o", output_filename,
        ]
        
        if not LEAVE_TEMP_FILES:
            command.append(MANIM_CACHE_FLAG)
            
        try:
            result = subprocess.run(command, check=True, capture_output=True, text=True, encoding='utf-8')

            # Find and move the final MP4 file
            if not LEAVE_TEMP_FILES:
                found_file = False
                for root, dirs, files in os.walk(manim_media_dir):
                    if output_filename in files:
                        source_path = os.path.join(root, output_filename)
                        destination_path = os.path.join(script_dir, output_filename)
                        shutil.move(source_path, destination_path)
                        found_file = True
                        break
                if not found_file:
                    tqdm.write(f"Warning: Could not find rendered file '{output_filename}' to move it.", file=sys.stderr)

        except FileNotFoundError:
            tqdm.write("\n--- FATAL ERROR ---", file=sys.stderr)
            tqdm.write("Command 'manim' not found. Is it in your PATH?", file=sys.stderr)
            if os.path.exists(temp_script_name): os.remove(temp_script_name)
            sys.exit(1)
        except subprocess.CalledProcessError as e:
            tqdm.write(f"\n--- ERROR rendering {svg_file} ---", file=sys.stderr)
            tqdm.write(e.stderr, file=sys.stderr)
        finally:
            if os.path.exists(temp_script_name):
                os.remove(temp_script_name)

    # Clean up the entire 'media' directory after the loop is done
    if not LEAVE_TEMP_FILES and os.path.exists(manim_media_dir):
        try:
            shutil.rmtree(manim_media_dir)
            print("\n--- Cleanup complete. ---")
        except OSError as e:
            print(f"Error: Could not remove the directory {manim_media_dir}.", file=sys.stderr)
            print(f"Reason: {e.strerror}", file=sys.stderr)
    
    print("\n--- All animations are complete. ---")