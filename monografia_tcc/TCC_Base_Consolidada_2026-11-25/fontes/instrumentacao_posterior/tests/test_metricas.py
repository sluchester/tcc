"""Dados sintéticos, exclusivos dos testes; não são resultados de bancada."""
import csv
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/'configurador_usb'))
from metricas import parse_dump, summarize, export, distribution
spec=importlib.util.spec_from_file_location('installer',BASE/'tools'/'instalar_metricas.py')
installer=importlib.util.module_from_spec(spec);spec.loader.exec_module(installer)


def dump(result='timeout', actual=2, recognized=2):
    return f'''I (1) rf_metrics: METRIC_BEGIN,session=123,trial=1,planned=2,actual={actual},recognized={recognized},rows=2,overflow=0
I (2) rf_metrics: METRIC_ROW,123,1,1,a,14363809,1000,1100,1200,201000,success,0
I (3) rf_metrics: METRIC_ROW,123,1,2,b,14363810,1000000,1000100,-1,9000000,{result},0
I (4) rf_metrics: METRIC_END,session=123,trial=1,rows=2
'''


class MetricsTests(unittest.TestCase):
    def test_success_failure_denominators_and_latency(self):
        meta,rows=parse_dump(dump()); result=summarize(meta,rows)
        self.assertEqual(result['submitted'],2)
        self.assertEqual(result['matter_success_pct'],50)
        self.assertEqual(result['rf_to_confirmation']['median_ms'],200)
        self.assertEqual(result['request_to_confirmation']['median_ms'],199.9)
        self.assertEqual(result['results']['timeout'],1)

    def test_missing_row_refused(self):
        with self.assertRaises(ValueError):parse_dump('\n'.join(l for l in dump().splitlines() if 'ROW,123,1,2' not in l))

    def test_missing_end_refused(self):
        with self.assertRaises(ValueError):parse_dump('\n'.join(dump().splitlines()[:-1]))

    def test_corrupted_line_refused(self):
        with self.assertRaises(ValueError):parse_dump(dump().replace('201000,success','2GARBLED,success'))

    def test_wrong_trial_refused(self):
        with self.assertRaises(ValueError):parse_dump(dump().replace('ROW,123,1,2','ROW,123,2,2'))

    def test_duplicate_id_refused(self):
        with self.assertRaises(ValueError):parse_dump(dump().replace('ROW,123,1,2','ROW,123,1,1'))

    def test_overflow_refused(self):
        with self.assertRaises(ValueError):parse_dump(dump().replace('overflow=0','overflow=1'))

    def test_pending_refused(self):
        with self.assertRaises(ValueError):parse_dump(dump('pending'))

    def test_empty_trial(self):
        text='''rf_metrics: METRIC_BEGIN,session=123,trial=1,planned=100,actual=100,recognized=0,rows=0,overflow=0
rf_metrics: METRIC_END,session=123,trial=1,rows=0'''
        meta,rows=parse_dump(text);summary=summarize(meta,rows)
        self.assertIsNone(summary['matter_success_pct'])
        self.assertIsNone(summary['rf_to_confirmation']['median_ms'])
        self.assertEqual(summary['rf_count_ratio_pct'],0)

    def test_p95_nearest_rank(self):
        self.assertEqual(distribution(list(range(1,101)))['p95_ms'],95)

    def test_csv_blank_latency_on_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'trial.csv';export(dump(),path)
            with path.open() as handle:rows=list(csv.DictReader(handle))
            self.assertEqual(rows[0]['rf_matter_ms'],'200.0')
            self.assertEqual(rows[1]['rf_matter_ms'],'')
            self.assertTrue(path.with_suffix('.resumo.json').exists())
            self.assertTrue(path.with_suffix('.dump.txt').exists())

    def test_counts_above_physical_not_hidden(self):
        meta,rows=parse_dump(dump(actual=1));summary=summarize(meta,rows)
        self.assertEqual(summary['rf_count_ratio_pct'],200)
        self.assertTrue(any('possível duplicação' in n for n in summary['notes']))

    def test_installer_hook_idempotent(self):
        driver='void app_driver_client_invoke_command_callback(int peer_device, int req_handle, int priv_data)\n{\n}\n'
        changed=installer.patch_driver(driver)
        self.assertEqual(changed.count(installer.HOOK),1)
        self.assertEqual(installer.patch_driver(changed),changed)

    def test_unknown_source_not_patched(self):
        with self.assertRaises(ValueError):installer.patch_adapter('// unknown')
        with self.assertRaises(ValueError):installer.patch_driver('// unknown')


if __name__=='__main__':unittest.main()
