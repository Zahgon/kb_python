import os
import gzip
from typing import Dict, List, Optional, Union

from Bio import SeqIO
import pandas as pd
import numpy as np

from typing_extensions import Literal

from .utils import make_directory, get_bustools_binary_path, run_executable, get_bustools_version

from .count import kallisto_bus, bustools_capture, bustools_sort, stream_fastqs

from .logging import logger


def bustools_text(
    bus_path: str,
    out_path: str,
    flags: bool = False,
):
    """Runs `bustools text`.

    Args:
        bus_path: Path to BUS file to convert to text format
        out_dir: Path to output txt file path
        flags: Whether to include the flags columns
    """
    pass


def bustools_fromtext(txt_path: str, out_path: str):
    """Runs `bustools fromtext`.

    Args:
        bus_path: Path to text file to convert to BUS format
        out_dir: Path to output BUS file
    """
    pass


def bustools_extract(
    sorted_bus_path: str,
    out_path: str,
    fastqs: Union[str, List[str]],
    num_fastqs: int,
) -> Dict[str, str]:
    """
    Extract reads from a BUS file using bustools.
    Args:
        sorted_bus_path: path to a BUS file sorted by flag using bustools sort --flag
        out_path: Output directory for FASTQ files
        fastqs: FASTQ file(s) from which to extract reads
        num_fastqs: Number of FASTQ file(s) per run

    Returns:
        Dictionary containing path to generated BUS file
    """
    pass


def is_gzipped(file_path):
    """
    Checks if a file is gzipped by reading its magic number.
    """
    pass


def read_headers_from_fastq(fastq_file):
    """
    Reads headers from a FASTQ file and returns a set of headers.
    """
    pass


def extract_matching_reads_by_header(
    input_fastq, reference_fastq, output_fastq
):
    """
    Extracts reads from the reference FASTQ (.gz) file that are NOT present in the input FASTQ (.gz) file
    based on headers and writes them to the output FASTQ (.gz) file.
    """
    pass


def get_mm_ecs(t2g_path, txnames, temp_dir):
    """
    Gets a list of equivalence classes that map to multiple genes.
    """
    pass


def remove_mm_from_bus(t2g_path, txnames, temp_dir, bus_in):
    """
    Removes rows containing equivalence classes that map to multiple genes from the bus file.
    """
    pass


def remove_mm_from_mc(t2g_path, txnames, temp_dir):
    """
    Replaces transcript entries with -1 for equivalence classes that map to multiple genes in the matrix.ec file.
    (These cannot simply be removed, otherwise bustools capture cannot parse the equivalence classes anymore.
    """
    pass


@logger.namespaced("extract")
def extract(
    fastq: str,
    index_path: str,
    targets: list[str],
    out_dir: str,
    target_type: Literal["gene", "transcript"],
    extract_all: bool = False,
    extract_all_fast: bool = False,
    extract_all_unmapped: bool = False,
    mm: bool = False,
    t2g_path: Optional[str] = None,
    temp_dir: str = "tmp",
    threads: int = 8,
    aa: bool = False,
    strand: Optional[Literal["unstranded", "forward", "reverse"]] = None,
    numreads: Optional[int] = None,
):
    """
    Extracts sequencing reads that were pseudo-aligned to an index for specific genes/transcripts.

    fastq: Single fastq file containing sequencing reads
    index_path: Path to kallisto index
    targets: Gene or transcript names for which to extract the raw reads that align to the index
    out_dir: Path to output directory
    target_type: 'gene' (default) or 'transcript' -> Defines whether targets are gene or transcript names
    extract_all: Extracts reads for all genes or transcripts (as defined in target_type), defaults to `False`.
        Might take a long time to run when the reference index contains a large number of genes.
        Set targets = None when using extract_all
    extract_all_fast: Extracts all pseudo-aligned reads, defaults to `False`.
        Does not break down output by gene/transcript.
        Set targets = None when using extract_all_fast
    extract_all_unmapped: Extracts all unmapped reads, defaults to `False`.
        Set targets = None when using extract_all_unmapped
    mm: Also extract reads that multi-mapped to several genes, defaults to `False`
    t2g_path: Path to transcript-to-gene mapping file
        (required when mm = False, target_type = 'gene'
        (and extract_all_fast and extract_all_unmapped = False),
        OR extract_all = True)
    temp_dir: Path to temporary directory, defaults to `tmp`
    threads: Number of threads to use, defaults to `8`
    aa: Align to index generated from a FASTA-file containing amino acid sequences, defaults to `False`
    strand: Strandedness, defaults to `None`
    numreads: Maximum number of reads to process from supplied input

    Returns:
    Raw reads that were pseudo-aligned to the index by kallisto for each specified gene/transcript.
    """
    pass
