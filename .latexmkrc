# latexmk configuration: `latexmk` builds notes.tex into build/
@default_files = ('notes.tex');
$pdf_mode = 1;
$out_dir = 'build';
$pdflatex = 'pdflatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';
