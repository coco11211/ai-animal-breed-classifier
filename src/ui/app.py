"""
Modern Windows 11 UI Application using Flet
"""
import os
import sys
import time
import threading
from pathlib import Path

import flet as ft
from PIL import Image

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import config
from src.models.breed_classifier import get_classifier
from src.utils.image_processor import ImageProcessor


class AnimalBreedClassifierApp:
    """Main application class"""

    def __init__(self, page: ft.Page):
        self.page = page
        self.classifier = None
        self.current_image_path = None
        self.classification_history = []

        # UI Components
        self.image_display = None
        self.result_container = None
        self.loading_indicator = None
        self.status_text = None
        self.file_picker = None

        # Initialize app
        self.setup_page()
        self.build_ui()

        # Load model in background
        threading.Thread(target=self.load_model, daemon=True).start()

    def setup_page(self):
        """Configure page settings"""
        self.page.title = config.APP_NAME
        self.page.window_width = config.WINDOW_WIDTH
        self.page.window_height = config.WINDOW_HEIGHT
        self.page.window_min_width = config.WINDOW_MIN_WIDTH
        self.page.window_min_height = config.WINDOW_MIN_HEIGHT
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.padding = 0
        self.page.bgcolor = config.BACKGROUND_COLOR

        # Custom theme
        self.page.theme = ft.Theme(
            color_scheme_seed=config.THEME_COLOR,
            use_material3=True,
        )

    def load_model(self):
        """Load AI model in background"""
        try:
            self.update_status("Loading AI model...", color=config.THEME_COLOR)
            self.classifier = get_classifier()
            self.update_status("Ready to classify!", color=config.SUCCESS_COLOR)
        except Exception as e:
            self.update_status(f"Error loading model: {str(e)}", color=config.ERROR_COLOR)

    def build_ui(self):
        """Build the main UI"""
        # File picker
        self.file_picker = ft.FilePicker(on_result=self.on_file_picked)
        self.page.overlay.append(self.file_picker)

        # Header
        header = self.build_header()

        # Main content area
        content = self.build_content()

        # Footer
        footer = self.build_footer()

        # Main layout
        main_layout = ft.Column(
            controls=[
                header,
                ft.Divider(height=1, color=ft.colors.OUTLINE_VARIANT),
                content,
                ft.Divider(height=1, color=ft.colors.OUTLINE_VARIANT),
                footer,
            ],
            spacing=0,
            expand=True,
        )

        self.page.add(main_layout)

    def build_header(self):
        """Build header section"""
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Icon(
                        ft.icons.PETS_ROUNDED,
                        size=32,
                        color=config.THEME_COLOR
                    ),
                    ft.Text(
                        config.APP_NAME,
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=config.TEXT_COLOR,
                    ),
                    ft.Container(expand=True),
                    ft.IconButton(
                        icon=ft.icons.LIGHT_MODE_OUTLINED,
                        icon_size=20,
                        tooltip="Toggle theme",
                        on_click=self.toggle_theme,
                    ),
                    ft.IconButton(
                        icon=ft.icons.INFO_OUTLINE_ROUNDED,
                        icon_size=20,
                        tooltip="About",
                        on_click=self.show_about,
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
            ),
            padding=ft.padding.symmetric(horizontal=20, vertical=15),
            bgcolor=config.CARD_COLOR,
        )

    def build_content(self):
        """Build main content area"""
        # Image display area
        self.image_display = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(
                        ft.icons.IMAGE_OUTLINED,
                        size=100,
                        color=ft.colors.OUTLINE,
                    ),
                    ft.Text(
                        "No image selected",
                        size=16,
                        color=ft.colors.OUTLINE,
                    ),
                    ft.Container(height=10),
                    ft.ElevatedButton(
                        text="Select Image",
                        icon=ft.icons.UPLOAD_FILE_ROUNDED,
                        on_click=lambda _: self.file_picker.pick_files(
                            allow_multiple=False,
                            allowed_extensions=["jpg", "jpeg", "png", "bmp", "webp"],
                            dialog_title="Select an animal image"
                        ),
                        style=ft.ButtonStyle(
                            color=ft.colors.WHITE,
                            bgcolor=config.THEME_COLOR,
                        ),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            bgcolor=ft.colors.SURFACE_VARIANT,
            border_radius=12,
            padding=40,
            expand=True,
            alignment=ft.alignment.center,
        )

        # Result display area
        self.result_container = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "Classification Results",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Container(height=10),
                    ft.Text(
                        "Upload an image to get started",
                        size=14,
                        color=ft.colors.OUTLINE,
                    ),
                ],
                spacing=10,
            ),
            bgcolor=config.CARD_COLOR,
            border_radius=12,
            padding=20,
            expand=True,
        )

        # Loading indicator
        self.loading_indicator = ft.ProgressRing(
            visible=False,
            width=40,
            height=40,
        )

        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=self.image_display,
                        expand=2,
                        padding=10,
                    ),
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                self.result_container,
                                ft.Container(
                                    content=self.loading_indicator,
                                    alignment=ft.alignment.center,
                                    padding=10,
                                ),
                            ],
                            spacing=10,
                        ),
                        expand=1,
                        padding=10,
                    ),
                ],
                spacing=0,
                expand=True,
            ),
            padding=10,
            expand=True,
        )

    def build_footer(self):
        """Build footer section"""
        self.status_text = ft.Text(
            "Welcome! Select an image to classify.",
            size=12,
            color=ft.colors.OUTLINE,
        )

        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Icon(ft.icons.INFO_OUTLINE, size=16, color=ft.colors.OUTLINE),
                    self.status_text,
                    ft.Container(expand=True),
                    ft.Text(
                        f"v{config.APP_VERSION}",
                        size=12,
                        color=ft.colors.OUTLINE,
                    ),
                ],
                spacing=8,
            ),
            padding=ft.padding.symmetric(horizontal=20, vertical=10),
            bgcolor=config.CARD_COLOR,
        )

    def on_file_picked(self, e: ft.FilePickerResultEvent):
        """Handle file selection"""
        if e.files and len(e.files) > 0:
            file_path = e.files[0].path
            self.process_image(file_path)

    def process_image(self, file_path):
        """Process selected image"""
        try:
            # Validate image
            is_valid, error_msg = ImageProcessor.validate_image(file_path)
            if not is_valid:
                self.show_error(error_msg)
                return

            self.current_image_path = file_path

            # Display image
            self.display_image(file_path)

            # Classify image
            self.classify_image(file_path)

        except Exception as e:
            self.show_error(f"Error processing image: {str(e)}")

    def display_image(self, file_path):
        """Display selected image"""
        try:
            # Prepare image for display
            img = ImageProcessor.prepare_for_display(file_path, max_display_size=(500, 500))

            # Save temporary file for display
            temp_path = os.path.join(config.TEMP_DIR, "current_display.png")
            img.save(temp_path)

            # Update UI
            self.image_display.content = ft.Column(
                controls=[
                    ft.Image(
                        src=temp_path,
                        fit=ft.ImageFit.CONTAIN,
                        border_radius=8,
                    ),
                    ft.Container(height=10),
                    ft.Row(
                        controls=[
                            ft.ElevatedButton(
                                text="Select Different Image",
                                icon=ft.icons.UPLOAD_FILE_ROUNDED,
                                on_click=lambda _: self.file_picker.pick_files(
                                    allow_multiple=False,
                                    allowed_extensions=["jpg", "jpeg", "png", "bmp", "webp"],
                                ),
                                style=ft.ButtonStyle(
                                    color=ft.colors.WHITE,
                                    bgcolor=config.THEME_COLOR,
                                ),
                            ),
                            ft.ElevatedButton(
                                text="Classify Again",
                                icon=ft.icons.REFRESH_ROUNDED,
                                on_click=lambda _: self.classify_image(self.current_image_path),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
            )
            self.page.update()

        except Exception as e:
            self.show_error(f"Error displaying image: {str(e)}")

    def classify_image(self, file_path):
        """Classify the image"""
        if not self.classifier:
            self.show_error("Model not loaded yet. Please wait...")
            return

        # Show loading
        self.loading_indicator.visible = True
        self.update_status("Classifying image...", color=config.THEME_COLOR)
        self.page.update()

        # Run classification in background
        threading.Thread(
            target=self._classify_worker,
            args=(file_path,),
            daemon=True
        ).start()

    def _classify_worker(self, file_path):
        """Worker thread for classification"""
        try:
            # Perform classification
            results = self.classifier.predict_detailed(file_path, top_k=5)

            # Update UI on main thread
            self.page.run_thread_safe(
                lambda: self.display_results(results)
            )

        except Exception as e:
            self.page.run_thread_safe(
                lambda: self.show_error(f"Classification error: {str(e)}")
            )
        finally:
            self.loading_indicator.visible = False
            self.page.update()

    def display_results(self, results):
        """Display classification results"""
        if not results['success']:
            self.show_error(results.get('error', 'Classification failed'))
            return

        top_breed = results['top_breed']
        top_confidence = results['top_confidence']
        animal_type = results['animal_type']
        predictions = results['predictions']

        # Build result cards
        result_cards = []

        # Top result card
        top_card = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(
                                ft.icons.PETS_ROUNDED if animal_type == "dog" else ft.icons.CATCHING_POKEMON_ROUNDED,
                                size=32,
                                color=config.THEME_COLOR,
                            ),
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        top_breed,
                                        size=18,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Text(
                                        f"{animal_type.title()} • {top_confidence*100:.1f}% confident",
                                        size=12,
                                        color=ft.colors.OUTLINE,
                                    ),
                                ],
                                spacing=2,
                                expand=True,
                            ),
                        ],
                        spacing=10,
                    ),
                    ft.Container(height=5),
                    ft.ProgressBar(
                        value=top_confidence,
                        color=config.SUCCESS_COLOR,
                        bgcolor=ft.colors.SURFACE_VARIANT,
                        height=8,
                        border_radius=4,
                    ),
                ],
                spacing=8,
            ),
            bgcolor=ft.colors.SURFACE_VARIANT,
            border_radius=8,
            padding=15,
        )
        result_cards.append(top_card)

        # Other predictions
        if len(predictions) > 1:
            result_cards.append(
                ft.Text(
                    "Other Possibilities:",
                    size=14,
                    weight=ft.FontWeight.W_500,
                )
            )

            for pred in predictions[1:]:
                breed = pred['breed']
                confidence = pred['confidence']
                animal = pred['animal_type']

                card = ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        breed,
                                        size=14,
                                        weight=ft.FontWeight.W_500,
                                        expand=True,
                                    ),
                                    ft.Text(
                                        f"{confidence*100:.1f}%",
                                        size=12,
                                        color=ft.colors.OUTLINE,
                                    ),
                                ],
                            ),
                            ft.ProgressBar(
                                value=confidence,
                                color=config.THEME_COLOR,
                                bgcolor=ft.colors.SURFACE_VARIANT,
                                height=4,
                                border_radius=2,
                            ),
                        ],
                        spacing=5,
                    ),
                    padding=ft.padding.symmetric(vertical=5),
                )
                result_cards.append(card)

        # Update result container
        self.result_container.content = ft.Column(
            controls=[
                ft.Text(
                    "Classification Results",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Container(height=5),
                *result_cards,
            ],
            spacing=10,
            scroll=ft.ScrollMode.AUTO,
        )

        self.update_status(
            f"Classified as {top_breed} ({top_confidence*100:.1f}% confidence)",
            color=config.SUCCESS_COLOR
        )

        # Add to history
        self.classification_history.append({
            'image_path': self.current_image_path,
            'breed': top_breed,
            'confidence': top_confidence,
            'animal_type': animal_type,
            'timestamp': time.time(),
        })

        self.page.update()

    def show_error(self, message):
        """Show error message"""
        self.update_status(f"Error: {message}", color=config.ERROR_COLOR)

        # Show error dialog
        dialog = ft.AlertDialog(
            title=ft.Text("Error"),
            content=ft.Text(message),
            actions=[
                ft.TextButton("OK", on_click=lambda e: self.close_dialog(dialog)),
            ],
        )
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()

    def show_about(self, e):
        """Show about dialog"""
        dialog = ft.AlertDialog(
            title=ft.Text("About"),
            content=ft.Column(
                controls=[
                    ft.Text(
                        config.APP_NAME,
                        size=18,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(f"Version {config.APP_VERSION}"),
                    ft.Container(height=10),
                    ft.Text(
                        "AI-powered animal breed classification application using deep learning.",
                        size=12,
                    ),
                    ft.Container(height=10),
                    ft.Text(
                        "Supports dog and cat breed identification with high accuracy.",
                        size=12,
                    ),
                ],
                tight=True,
                spacing=5,
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda e: self.close_dialog(dialog)),
            ],
        )
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()

    def close_dialog(self, dialog):
        """Close dialog"""
        dialog.open = False
        self.page.update()

    def toggle_theme(self, e):
        """Toggle dark/light theme"""
        if self.page.theme_mode == ft.ThemeMode.LIGHT:
            self.page.theme_mode = ft.ThemeMode.DARK
            e.control.icon = ft.icons.DARK_MODE_OUTLINED
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
            e.control.icon = ft.icons.LIGHT_MODE_OUTLINED
        self.page.update()

    def update_status(self, message, color=None):
        """Update status text"""
        if self.status_text:
            self.status_text.value = message
            if color:
                self.status_text.color = color
            self.page.update()


def main(page: ft.Page):
    """Main entry point for Flet app"""
    AnimalBreedClassifierApp(page)
