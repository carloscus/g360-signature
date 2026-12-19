"""Tests basicos del widget g360_signature para Flet 1.x."""

import flet as ft

from g360_flet.g360_signature import (
    G360Signature,
    g360_own,
    g360_powered,
    g360_footer,
)
import g360_flet


def test_version():
    assert g360_flet.__version__ == "1.2.0"


def test_imports():
    from g360_flet import g360_signature  # noqa: F401
    assert G360Signature is not None
    assert g360_own is not None
    assert g360_powered is not None
    assert g360_footer is not None


def test_own_instantiation():
    w = G360Signature(mode="own")
    assert w.mode == "own"
    assert w._version is None


def test_powered_with_version():
    w = G360Signature(mode="powered", version="3.1")
    assert w.mode == "powered"
    assert w.version == "3.1"
    assert w._version == "3.1"


def test_invalid_mode_raises():
    try:
        G360Signature(mode="invalido")
    except ValueError:
        return
    raise AssertionError("Se esperaba ValueError para mode invalido")


def test_g360_own_returns_widget():
    w = g360_own()
    assert isinstance(w, G360Signature)
    assert w.mode == "own"


def test_g360_powered_returns_widget():
    w = g360_powered(version="1.0")
    assert isinstance(w, G360Signature)
    assert w.mode == "powered"
    assert w.version == "1.0"


def test_g360_footer_returns_container_with_widget():
    footer = g360_footer(version="2.0")
    assert isinstance(footer, ft.Container)
    assert isinstance(footer.content, G360Signature)
    assert footer.content.mode == "powered"
    assert footer.content.version == "2.0"


def test_is_dark_without_page_returns_false():
    w = G360Signature(mode="own")
    assert w._is_dark() is False


def test_build_returns_controls():
    w = G360Signature(mode="own")
    result = w.build()
    assert result == w.controls
    assert len(w.controls) > 0


def test_setters_before_mount_do_not_raise():
    w = G360Signature(mode="own")
    w.mode = "powered"
    w.version = "3.1"
    w.grayscale = True
    assert w.mode == "powered"
    assert w.version == "3.1"
    assert w.grayscale is True
