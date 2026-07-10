%global tl_name beamertheme-spectrum
%global tl_revision 77770

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.6
Release:	%{tl_revision}.1
Summary:	A clean beamer/ltx-talk theme with a big title graphic
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/beamer-contrib/themes/beamertheme-spectrum
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamertheme-spectrum.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamertheme-spectrum.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
Requires(pre):	texlive-tlpkg
Requires:	texlive(beamer)
Requires:	texlive(pgf)
Requires:	texlive(tools)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a clean beamer/ltx-talk theme with a big title
graphic. The theme is deliberately fairly clean and simple in order to
not distract too much from the content. The one vanity are the big
graphics on the title, section, and standout slides.

%prep
%setup -q -c -a1
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/doc
%dir %{_datadir}/texmf-dist/tex
%dir %{_datadir}/texmf-dist/doc/latex
%dir %{_datadir}/texmf-dist/tex/latex
%dir %{_datadir}/texmf-dist/doc/latex/beamertheme-spectrum
%dir %{_datadir}/texmf-dist/tex/latex/beamertheme-spectrum
%doc %{_datadir}/texmf-dist/doc/latex/beamertheme-spectrum/DEPENDS.txt
%doc %{_datadir}/texmf-dist/doc/latex/beamertheme-spectrum/README.md
%doc %{_datadir}/texmf-dist/doc/latex/beamertheme-spectrum/beamertheme-spectrum-doc-settings.sty
%doc %{_datadir}/texmf-dist/doc/latex/beamertheme-spectrum/beamertheme-spectrum-doc.pdf
%doc %{_datadir}/texmf-dist/doc/latex/beamertheme-spectrum/beamertheme-spectrum-doc.tex
%{_datadir}/texmf-dist/tex/latex/beamertheme-spectrum/beamertheme-spectrum-bg.jpg
%{_datadir}/texmf-dist/tex/latex/beamertheme-spectrum/beamerthemespectrum.sty
%{_datadir}/texmf-dist/tex/latex/beamertheme-spectrum/talkthemespectrum.sty
