<<<<<<< HEAD
# Manim SVG Logo Animator

A collection of Python scripts that use the Manim animation engine to automatically generate professional, 4K logo animations from SVG files.

This project allows you to place any number of SVG files into a folder and run a script to generate high-quality video animations for each one, complete with automated cleanup of temporary files.

![Example Animation](https://i.imgur.com/example.gif) <!-- It's a good idea to create a GIF of one of your animations and replace this link -->

---

## Features

-   **Batch Processing:** Animates all SVG files in the project directory automatically.
-   **Four Animation Styles:** Includes scripts for four different animation templates:
    1.  Logo with Text (Black Background)
    2.  Logo Only (Black Background)
    3.  Logo with Text (White Background)
    4.  Logo Only (White Background)
-   **4K Resolution:** Renders all animations in high-quality 4K (3840x2160).
-   **Custom Fonts:** Easily configure the font family and weight for text animations.
-   **Automatic Cleanup:** The scripts automatically move the final `.mp4` files to your main project folder and delete all intermediate Manim folders and files, leaving your workspace clean.
-   **Progress Bar:** Uses `tqdm` to display a helpful progress bar when rendering multiple files.

---

## Prerequisites

Before you can run these scripts, you need to have the following software installed:

1.  **Python:** Version 3.7 or newer. You can download it from [python.org](https://www.python.org/).
2.  **Manim Community Edition:** This is the animation engine that powers the scripts. Follow the official [Installation Guide](https://docs.manim.community/en/stable/installation.html) for your operating system.
3.  **Required Python Libraries:** You will need one additional Python library, `tqdm`. You can install it using pip:
    ```bash
    pip install tqdm
    ```

---

## How to Use

1.  **Clone or Download:** Get the script files from this repository and place them in a new folder on your computer.

2.  **Add Your Logos:** Place all the `.svg` files you want to animate into the **same folder** as the Python scripts. The script will automatically derive the text for the animation from the filename (e.g., `My_Awesome_Logo.svg` will become "My Awesome Logo").

3.  **Run the Script:** Open your terminal or command prompt, navigate to your project folder, and run the script for the style you want.

    -   **For Logo + Text on a black background:**
        ```bash
        python animate_logo_and_text.py
        ```
    -   **For Logo Only on a black background:**
        ```bash
        python animate_logo_only.py
        ```
    -   **For Logo + Text on a white background:**
        ```bash
        python animate_logo_and_text_white_bg.py
        ```
    -   **For Logo Only on a white background:**
        ```bash
        python animate_logo_only_white_bg.py
        ```

The script will start rendering, displaying a progress bar. Once finished, you will find the final `.mp4` video files in the same folder.

---

## Customization

You can easily customize the output by editing the **`# --- SCRIPT CONFIGURATION ---`** section at the top of any of the script files.

-   `MANIM_QUALITY`: Change the render quality. Options include:
    -   `-qk`: 4K (3840x2160) - Default
    -   `-qh`: High (1920x1080)
    -   `-qm`: Medium (1280x720)
    -   `-ql`: Low (854x480) - Good for fast testing.
-   `FONT_FAMILY`: The name of the font family to use (e.g., `"Rubik"`, `"Arial"`).
-   `FONT_WEIGHT`: The font weight to use (e.g., `"HEAVY"`, `"BOLD"`, `"NORMAL"`). *Note: The font must be installed on your system.*

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
=======
# manim-logo-animator
Create animation using Manim from your SVG
>>>>>>> e6ac75182e6f2cd4aab527b1f4a68304015b3139
