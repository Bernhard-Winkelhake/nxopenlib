import types
import pytest

import nxopenlib.cad.attributes as attrs


class DummyAttribute:
    """Simuliert ein NXOpen.AttributedObject"""
    def __init__(self, title, value, type_="String"):
        self.Title = title
        self.Value = value
        self.StringValue = str(value)
        self.Type = type_


class DummyObject:
    """Simuliert ein NXOpen.NXObject mit Attributen"""
    def __init__(self, attributes):
        self._attributes = attributes

    def GetUserAttributes(self):
        return self._attributes


def test_get_user_attribute_names():
    dummy = DummyObject([DummyAttribute("Material", "Steel"),
                         DummyAttribute("Version", 1)])
    names = attrs.get_user_attribute_names(dummy)
    assert "Material" in names
    assert "Version" in names


def test_get_attributes_dict():
    dummy = DummyObject([DummyAttribute("Material", "Steel"),
                         DummyAttribute("Version", 1)])
    result = attrs.get_attributes_dict(dummy)
    assert result["Material"] == "Steel"
    assert result["Version"] == "1"   # weil als String gespeichert wird


def test_get_user_attribute_names_none():
    # sollte einfach eine leere Liste zurückgeben
    names = attrs.get_user_attribute_names(None)
    assert names == []


def test_get_attributes_dict_none():
    result = attrs.get_attributes_dict(None)
    assert result == {}

