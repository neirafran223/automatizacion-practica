# -*- coding: utf-8 -*-
"""Pruebas focalizadas para reglas de conversión de planillas."""
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import openpyxl

from webapp import helpers


class ConversionRulesTest(unittest.TestCase):
    def test_normalizes_prefix_without_changing_identifier_format(self):
        cases = {
            'L-ABC_12.x': 'H-ABC_12.x',
            'H-L-STYLE/77': 'H-STYLE/77',
            'h-style 77': 'H-style 77',
            'STYLE_77.X': 'H-STYLE_77.X',
            'H-STYLE_77.X': 'H-STYLE_77.X',
            'H7-STYLE': 'H-H7-STYLE',
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                self.assertEqual(helpers._con_prefijo_h(source), expected)

    def test_title_appends_unprefixed_model_and_does_not_duplicate_it(self):
        titulo, _ = helpers._titulo_final(
            'Delantal Clinico Hombre Tela Elasticada', 'H-RIP-101-1',
            'H-RIP-101-1')
        self.assertEqual(
            titulo,
            'Delantal Clinico Hombre Tela Elasticada RIP-101-1')

        titulo, _ = helpers._titulo_final(
            'Delantal Clinico H-L-STYLE/77', 'H-STYLE/77', 'H-STYLE/77')
        self.assertEqual(titulo, 'Delantal Clinico STYLE/77')

    def test_title_keeps_model_at_end_within_sixty_characters(self):
        titulo, _ = helpers._titulo_final(
            'Delantal clinico de tela elasticada para mujer de manga larga',
            'H-STYLE-123456789', 'H-SKU-123456789')
        self.assertLessEqual(len(titulo), 60)
        self.assertTrue(titulo.endswith('STYLE-123456789'))
        self.assertNotIn('H-STYLE-123456789', titulo)

    def test_random_eans_are_valid_thirteen_digit_and_unique(self):
        usados = set()
        eans = [helpers._ean_unico(usados) for _ in range(12)]
        self.assertEqual(len(eans), len(set(eans)))
        self.assertTrue(all(helpers._ean_valido(ean) for ean in eans))

    def test_keeps_valid_ean_and_replaces_duplicate(self):
        ctx = {'usados_ean': set(), 'ean_nuevos': 0}
        original = '4006381333931'
        primero = helpers._valor_conversion(
            'CODIGO UNIVERSAL DE PRODUCTO', original, ctx)
        repetido = helpers._valor_conversion(
            'CODIGO UNIVERSAL DE PRODUCTO', original, ctx)

        self.assertEqual(primero, original)
        self.assertNotEqual(repetido, original)
        self.assertTrue(helpers._ean_valido(repetido))
        self.assertEqual(ctx['ean_nuevos'], 1)

    def test_generates_ean_when_output_has_column_but_source_does_not(self):
        wb_source = openpyxl.Workbook()
        ws_source = wb_source.active
        ws_source.append(['SKU', 'MODELO', 'TITULO'])
        ws_source.append(['L-STYLE-22', 'H-L-STYLE-22', 'Delantal clinico'])

        wb_output = openpyxl.Workbook()
        ws_output = wb_output.active
        ws_output.append(['TITULO', 'SKU', 'MODELO', 'CODIGO UNIVERSAL DE PRODUCTO'])

        cols_v = {
            'SKU': (1, 'SKU'),
            'MODELO': (2, 'MODELO'),
            'TITULO': (3, 'TITULO'),
        }
        cols_n = {
            'TITULO': (1, 'TITULO'),
            'SKU': (2, 'SKU'),
            'MODELO': (3, 'MODELO'),
            'CODIGO UNIVERSAL DE PRODUCTO': (4, 'CODIGO UNIVERSAL DE PRODUCTO'),
        }
        pares = [('TITULO', 3, 1), ('SKU', 1, 2), ('MODELO', 2, 3)]
        ctx = {
            'placeholders': set(),
            'usados_ean': set(),
            'usados_sku': set(),
            'ean_nuevos': 0,
            'titulos_ajustados': 0,
            'sin_h': 0,
        }
        rp = SimpleNamespace(norm=lambda value: str(value).strip().upper())
        with patch.object(helpers, '_rp', return_value=rp):
            helpers._escribir_fila(
                ws_source, 2, ws_output, 2, pares, cols_n, cols_v, ctx)

        ean = ws_output.cell(2, 4).value
        self.assertTrue(helpers._ean_valido(ean))
        self.assertEqual(ctx['ean_nuevos'], 1)
        self.assertEqual(ws_output.cell(2, 2).value, 'H-STYLE-22')
        self.assertEqual(ws_output.cell(2, 3).value, 'H-STYLE-22')
        self.assertEqual(
            ws_output.cell(2, 1).value, 'Delantal clinico STYLE-22')
        wb_source.close()
        wb_output.close()


if __name__ == '__main__':
    unittest.main()
