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
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(beamer)
Requires:	texlive(pgf)
Requires:	texlive(tools)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a clean beamer/ltx-talk theme with a big title
graphic. The theme is deliberately fairly clean and simple in order to
not distract too much from the content. The one vanity are the big
graphics on the title, section, and standout slides.

