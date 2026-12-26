set notermguicolors background=dark nonumber laststatus=0 noshowcmd noruler shortmess+=FI noswapfile
set fillchars=eob:\ 
autocmd VimEnter * hi Normal ctermbg=NONE | hi NormalNC ctermbg=NONE | call cursor(18,1) | call timer_start(5000, {-> execute('redraw! | echo ""','')})
