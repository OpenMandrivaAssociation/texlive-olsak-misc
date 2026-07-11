%global tl_name olsak-misc
%global tl_revision 79634

Name:		texlive-%{tl_name}
Epoch:		1
Version:	Jul.2026
Release:	%{tl_revision}.1
Summary:	Collection of plain TeX macros written by Petr Olsak
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/generic/olsak-misc
License:	pd
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/olsak-misc.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/olsak-misc.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a collection of various single-file plain TeX macros written by
Petr Olsak. The documentation is included in each file separately.
booklet.tex: re-orders PDF pages and collects them for booklet printing
circu.tex: features from circuitikz.sty enableda cnv.tex: conversion of
texts cnv-pu.tex: example of usage of cnv.tex --- pdf outlines in
Unicode cnv-word.tex: example of usage of cnv.tex --- word to word
conversion cropmarks.tex: adds crop-marks to arbitrary PDF documents
eparam.tex: Full expansion during parameter scanning fun-coffee.tex:
generates splotches in the document openclose.tex: repairs balanced text
between \Open ...\Close pair qrcode.tex: QR code generated at TeX level
scanbase.tex: parser of text-style mysql outputs scancsv.tex: parser of
CSV format seplist.tex: macros with alternative separators of a
parameter xmlparser.tex: parser of XML language

