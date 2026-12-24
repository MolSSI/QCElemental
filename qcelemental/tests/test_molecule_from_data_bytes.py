import pytest

from qcelemental.models.v1 import Molecule as MoleculeV1
from qcelemental.models.v2 import Molecule as MoleculeV2


@pytest.mark.parametrize("mol_cls", [MoleculeV1, MoleculeV2])
def test_from_data_autodetects_msgpack_bytes(mol_cls):
    mol = mol_cls(symbols=["H", "H"], geometry=[0.0, 0.0, 0.0, 0.0, 0.0, 1.4])
    raw = mol.serialize("msgpack-ext")
    assert isinstance(raw, bytes)

    reconstructed = mol_cls.from_data(raw)
    assert reconstructed.get_hash() == mol.get_hash()
