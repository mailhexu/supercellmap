<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, minimum-scale=1">
<meta name="generator" content="pdoc3 0.11.6">
<title>supercell API documentation</title>
<meta name="description" content="A helper class for building supercells">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/10up-sanitize.css/13.0.0/sanitize.min.css" integrity="sha512-y1dtMcuvtTMJc1yPgEqF0ZjQbhnc/bFhyvIyVNb9Zk5mIGtqVaAB1Ttl28su8AvFMOY0EwRbAe+HCLqj6W7/KA==" crossorigin>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/10up-sanitize.css/13.0.0/typography.min.css" integrity="sha512-Y1DYSb995BAfxobCkKepB1BqJJTPrOp3zPL74AWFugHHmmdcvO+C48WLrUOlhGMc0QG7AE3f7gmvvcrmX2fDoA==" crossorigin>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/default.min.css" crossorigin>
<style>:root{--highlight-color:#fe9}.flex{display:flex !important}body{line-height:1.5em}#content{padding:20px}#sidebar{padding:1.5em;overflow:hidden}#sidebar > *:last-child{margin-bottom:2cm}.http-server-breadcrumbs{font-size:130%;margin:0 0 15px 0}#footer{font-size:.75em;padding:5px 30px;border-top:1px solid #ddd;text-align:right}#footer p{margin:0 0 0 1em;display:inline-block}#footer p:last-child{margin-right:30px}h1,h2,h3,h4,h5{font-weight:300}h1{font-size:2.5em;line-height:1.1em}h2{font-size:1.75em;margin:2em 0 .50em 0}h3{font-size:1.4em;margin:1.6em 0 .7em 0}h4{margin:0;font-size:105%}h1:target,h2:target,h3:target,h4:target,h5:target,h6:target{background:var(--highlight-color);padding:.2em 0}a{color:#058;text-decoration:none;transition:color .2s ease-in-out}a:visited{color:#503}a:hover{color:#b62}.title code{font-weight:bold}h2[id^="header-"]{margin-top:2em}.ident{color:#900;font-weight:bold}pre code{font-size:.8em;line-height:1.4em;padding:1em;display:block}code{background:#f3f3f3;font-family:"DejaVu Sans Mono",monospace;padding:1px 4px;overflow-wrap:break-word}h1 code{background:transparent}pre{border-top:1px solid #ccc;border-bottom:1px solid #ccc;margin:1em 0}#http-server-module-list{display:flex;flex-flow:column}#http-server-module-list div{display:flex}#http-server-module-list dt{min-width:10%}#http-server-module-list p{margin-top:0}.toc ul,#index{list-style-type:none;margin:0;padding:0}#index code{background:transparent}#index h3{border-bottom:1px solid #ddd}#index ul{padding:0}#index h4{margin-top:.6em;font-weight:bold}@media (min-width:200ex){#index .two-column{column-count:2}}@media (min-width:300ex){#index .two-column{column-count:3}}dl{margin-bottom:2em}dl dl:last-child{margin-bottom:4em}dd{margin:0 0 1em 3em}#header-classes + dl > dd{margin-bottom:3em}dd dd{margin-left:2em}dd p{margin:10px 0}.name{background:#eee;font-size:.85em;padding:5px 10px;display:inline-block;min-width:40%}.name:hover{background:#e0e0e0}dt:target .name{background:var(--highlight-color)}.name > span:first-child{white-space:nowrap}.name.class > span:nth-child(2){margin-left:.4em}.inherited{color:#999;border-left:5px solid #eee;padding-left:1em}.inheritance em{font-style:normal;font-weight:bold}.desc h2{font-weight:400;font-size:1.25em}.desc h3{font-size:1em}.desc dt code{background:inherit}.source > summary,.git-link-div{color:#666;text-align:right;font-weight:400;font-size:.8em;text-transform:uppercase}.source summary > *{white-space:nowrap;cursor:pointer}.git-link{color:inherit;margin-left:1em}.source pre{max-height:500px;overflow:auto;margin:0}.source pre code{font-size:12px;overflow:visible;min-width:max-content}.hlist{list-style:none}.hlist li{display:inline}.hlist li:after{content:',\2002'}.hlist li:last-child:after{content:none}.hlist .hlist{display:inline;padding-left:1em}img{max-width:100%}td{padding:0 .5em}.admonition{padding:.1em 1em;margin:1em 0}.admonition-title{font-weight:bold}.admonition.note,.admonition.info,.admonition.important{background:#aef}.admonition.todo,.admonition.versionadded,.admonition.tip,.admonition.hint{background:#dfd}.admonition.warning,.admonition.versionchanged,.admonition.deprecated{background:#fd4}.admonition.error,.admonition.danger,.admonition.caution{background:lightpink}</style>
<style media="screen and (min-width: 700px)">@media screen and (min-width:700px){#sidebar{width:30%;height:100vh;overflow:auto;position:sticky;top:0}#content{width:70%;max-width:100ch;padding:3em 4em;border-left:1px solid #ddd}pre code{font-size:1em}.name{font-size:1em}main{display:flex;flex-direction:row-reverse;justify-content:flex-end}.toc ul ul,#index ul ul{padding-left:1em}.toc > ul > li{margin-top:.5em}}</style>
<style media="print">@media print{#sidebar h1{page-break-before:always}.source{display:none}}@media print{*{background:transparent !important;color:#000 !important;box-shadow:none !important;text-shadow:none !important}a[href]:after{content:" (" attr(href) ")";font-size:90%}a[href][title]:after{content:none}abbr[title]:after{content:" (" attr(title) ")"}.ir a:after,a[href^="javascript:"]:after,a[href^="#"]:after{content:""}pre,blockquote{border:1px solid #999;page-break-inside:avoid}thead{display:table-header-group}tr,img{page-break-inside:avoid}img{max-width:100% !important}@page{margin:0.5cm}p,h2,h3{orphans:3;widows:3}h1,h2,h3,h4,h5,h6{page-break-after:avoid}}</style>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js" integrity="sha512-D9gUyxqja7hBtkWpPWGt9wfbfaMGVt9gnyCvYa+jojwwPHLCzUm5i8rpk7vD7wNee9bA35eYIjobYPaQuKS1MQ==" crossorigin></script>
<script>window.addEventListener('DOMContentLoaded', () => {
hljs.configure({languages: ['bash', 'css', 'diff', 'graphql', 'ini', 'javascript', 'json', 'plaintext', 'python', 'python-repl', 'rust', 'shell', 'sql', 'typescript', 'xml', 'yaml']});
hljs.highlightAll();
/* Collapse source docstrings */
setTimeout(() => {
[...document.querySelectorAll('.hljs.language-python > .hljs-string')]
.filter(el => el.innerHTML.length > 200 && ['"""', "'''"].includes(el.innerHTML.substring(0, 3)))
.forEach(el => {
let d = document.createElement('details');
d.classList.add('hljs-string');
d.innerHTML = '<summary>"""</summary>' + el.innerHTML.substring(3);
el.replaceWith(d);
});
}, 100);
})</script>
</head>
<body>
<main>
<article id="content">
<header>
<h1 class="title">Module <code>supercell</code></h1>
</header>
<section id="section-intro">
<p>A helper class for building supercells</p>
</section>
<section>
</section>
<section>
</section>
<section>
<h2 class="section-title" id="header-functions">Functions</h2>
<dl>
<dt id="supercell.close_to_int"><code class="name flex">
<span>def <span class="ident">close_to_int</span></span>(<span>x, tol=0.0001)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def close_to_int(x, tol=1e-4):
    return np.allclose(x, np.round(x), atol=tol)</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.find_primitive_cell"><code class="name flex">
<span>def <span class="ident">find_primitive_cell</span></span>(<span>atoms, sc_matrix, origin_atom_id=None, thr=1e-05, perfect=True)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def find_primitive_cell(atoms,
                        sc_matrix,
                        origin_atom_id=None,
                        thr=1e-5,
                        perfect=True):
    &#34;&#34;&#34;
    Find a primitive cell atoms from the supercell atom structure.
    :param atoms: the supercell structure.
    :param sc_matrix: the matrix which maps the primitive cell to supercell.
    :param origin: the origin of the primitive cell.
    :param thr: the atoms which the reduced position is within -thr to 1.0+thr are considered as inside the primitive atoms
    :params perfect: True|False, whether the primitive cell should contains the same number of atoms .
    :returns: (patoms, selected)
    patoms: the primitive cell atoms
    selected: the selected indices of the atoms in the supercell.
    &#34;&#34;&#34;
    scell = atoms.get_cell().array
    inv_scmat = np.linalg.inv(sc_matrix.T)
    pcell = inv_scmat @ scell
    print(f&#34;{inv_scmat=}&#34;)

    xcart = atoms.get_positions()
    xred = atoms.get_scaled_positions()
    if origin_atom_id is not None:
        origin = xred[origin_atom_id]
    else:
        origin = np.zeros(3)
    # check if some atom is exactly at the origin.
    # if so, shift the positions by thr so that this atom is inside the cell
    if np.any(np.linalg.norm(xred - origin[None, :], axis=1) &lt; thr):
        xred += thr

    sc_xred = xred @ sc_matrix
    #np.all(sc_xred&lt;1 and sc_xred&gt;=0.0)
    #print(sc_xred&lt;1)
    x = np.logical_and(sc_xred &lt; 1, sc_xred &gt;= 0.0)
    selected = np.where(np.all(x, axis=0))[0]
    symbols = atoms.get_chemical_symbols()
    psymbols = [symbols[i] for i in selected]
    patoms = Atoms(symbols=psymbols, positions=xcart[selected], cell=pcell)
    ncell = abs(np.linalg.det(sc_matrix))
    natom= len(atoms)
    if perfect:
        assert len(symbols) == int(natom/ncell), &#34;The number of atoms in the found primitive cell does not equal to natom in the supercell divided by the size of the cell&#34;
    return atoms, selected</code></pre>
</details>
<div class="desc"><p>Find a primitive cell atoms from the supercell atom structure.
:param atoms: the supercell structure.
:param sc_matrix: the matrix which maps the primitive cell to supercell.
:param origin: the origin of the primitive cell.
:param thr: the atoms which the reduced position is within -thr to 1.0+thr are considered as inside the primitive atoms
:params perfect: True|False, whether the primitive cell should contains the same number of atoms .
:returns: (patoms, selected)
patoms: the primitive cell atoms
selected: the selected indices of the atoms in the supercell.</p></div>
</dd>
<dt id="supercell.map_to_primitive"><code class="name flex">
<span>def <span class="ident">map_to_primitive</span></span>(<span>atoms, primitive_atoms, offset=(0, 0, 0))</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def map_to_primitive(atoms, primitive_atoms, offset=(0, 0, 0)):
    &#34;&#34;&#34;
    Find the mapping of a supercell to a primitive cell.
    :param atoms: the positions of atoms
    :param primitive_atoms: 
    :param offset: 
    :param 0: 
    :param 0): 

    &#34;&#34;&#34;
    ilist = []
    Rlist = []
    offset = np.array(offset, dtype=float)
    ppos = primitive_atoms.get_positions()
    pos = atoms.get_positions()
    cell = primitive_atoms.get_cell()
    for p in pos:
        found = False
        for i, pp in enumerate(ppos):
            res0 = np.linalg.solve(cell.T, p - pp)
            res = smod(res0)
            if np.linalg.norm(res) &lt; 0.01:
                found = True
                R = res0 - res
                ilist.append(i)
                Rlist.append(R)
        if not found:
            print(&#34;Not found&#34;)
    return np.array(ilist, dtype=int), np.array(Rlist, dtype=int)</code></pre>
</details>
<div class="desc"><p>Find the mapping of a supercell to a primitive cell.
:param atoms: the positions of atoms
:param primitive_atoms:
:param offset:
:param 0:
:param 0):</p></div>
</dd>
<dt id="supercell.test"><code class="name flex">
<span>def <span class="ident">test</span></span>(<span>)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def test():
    sc_mat = np.diag([1, 1, 3])
    #sc_mat[0, 1] = 2
    spm = SupercellMaker(sc_matrix=sc_mat, center=False)
    print(&#34;sc_vec&#34;, spm.sc_vec)
    print(spm.sc_cell([1, 1, 1]))
    print(spm.sc_pos([[0.5, 1, 1]]))
    print(spm.sc_pos([[0.5, 1, 0.5]]))
    print(spm.sc_trans_invariant([&#39;Fe&#39;]))
    print(spm.sc_ijR({
        (0, 0, (0, 0, 1)): 1.2,
        (1, 1, (0, 0, 1)): 1.2,
    }, 2))
    print(spm.sc_index(indices=(1, 2)))
    print(spm.sc_index(indices=(1, 2), n_ind=4))
    from ase.atoms import Atoms
    atoms = Atoms(&#39;HO&#39;, positions=[[0, 0, 0], [0, 0.2, 0]], cell=[1, 1, 1])
    from ase.build import make_supercell
    atoms2 = make_supercell(atoms, sc_mat)
    atoms3 = spm.sc_atoms(atoms)
    # print(atoms2.get_positions())
    # print(atoms3.get_positions())
    assert (atoms2 == atoms3)
    assert (atoms2.get_positions() == atoms3.get_positions()).all()</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.test_find_primtive_cell"><code class="name flex">
<span>def <span class="ident">test_find_primtive_cell</span></span>(<span>)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def test_find_primtive_cell():
    atoms = Atoms(&#39;HO&#39;, positions=[[0, 0, 0], [0, 0.2, 0]], cell=[1, 1, 1])
    sc_matrix = np.diag([1, 1, 3])
    atoms2 = make_supercell(atoms, sc_matrix)
    patoms = find_primitive_cell(atoms2, sc_matrix)</code></pre>
</details>
<div class="desc"></div>
</dd>
</dl>
</section>
<section>
<h2 class="section-title" id="header-classes">Classes</h2>
<dl>
<dt id="supercell.SupercellBuilder"><code class="flex name class">
<span>class <span class="ident">SupercellBuilder</span></span>
<span>(</span><span>sc_matrix, center=False)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">class SupercellBuilder:

    def __init__(self, sc_matrix, center=False):
        &#34;&#34;&#34;
        a helper class for making supercells.
        sc_matrix, supercell matrix. sc_matrix .dot. unitcell = supercell
        &#34;&#34;&#34;
        sc_matrix = np.array(sc_matrix, dtype=int)
        if len(sc_matrix.flatten()) == 3:
            sc_matrix = np.diag(sc_matrix)
        elif sc_matrix.shape == (3, 3):
            pass
        else:
            raise ValueError(&#39;sc_matrix should be 3 or 3*3 matrix&#39;)
        self.sc_matrix = sc_matrix
        self.center = center
        if center:
            self.shift = np.array([0.5, 0.5, 0.5])
        else:
            self.shift = np.zeros(3, dtype=float)
        self.inv_scmat = np.linalg.inv(self.sc_matrix.T)
        self.build_sc_vec()
        self.ncell = int(round(abs(np.linalg.det(sc_matrix))))

    def to_red_sc(self, x):
        return np.dot(self.inv_scmat, x) + self.shift

    def build_sc_vec(self):
        eps_shift = np.sqrt(
            2.0) * 1.0E-8  # shift of the grid, so to avoid double counting
        #max_R = np.max(np.abs(self.sc_matrix)) * 3
        if self.center:
            minr = -0.5
            maxr = 0.5
        else:
            minr = 0.0
            maxr = 1.0
        sc_vec = []
        newcell = self.sc_matrix
        scorners_newcell = np.array([[0., 0., 0.], [0., 0., 1.], [0., 1., 0.],
                                     [0., 1., 1.], [1., 0., 0.], [1., 0., 1.],
                                     [1., 1., 0.], [1., 1., 1.]])
        corners = np.dot(scorners_newcell - self.shift, newcell)
        scorners = corners
        #rep = np.ceil(scorners.ptp(axis=0)).astype(&#39;int&#39;) + 1
        minrep = np.ceil(np.min(scorners, axis=0)).astype(&#39;int&#39;)
        maxrep = np.ceil(np.max(scorners, axis=0)).astype(&#39;int&#39;) + 1

        # sc_vec: supercell vector (map atom from unit cell to supercell)
        # for vec in product(range(rep[0]), range(rep[1]), range(rep[2])):
        for vec in product(range(minrep[0], maxrep[0]),
                           range(minrep[1], maxrep[1]),
                           range(minrep[2], maxrep[2])):
            # compute reduced coordinates of this candidate vector in the super-cell frame
            tmp_red = self.to_red_sc(vec)
            # check if in the interior
            if (not (tmp_red &lt;= -eps_shift).any()) and (
                    not (tmp_red &gt; 1.0 - eps_shift).any()):
                sc_vec.append(np.array(vec))

        # number of times unit cell is repeated in the super-cell
        num_sc = len(sc_vec)

        # check that found enough super-cell vectors
        if int(round(np.abs(np.linalg.det(self.sc_matrix)))) != num_sc:
            raise Exception(
                &#34;\n\nSuper-cell generation failed! Wrong number of super-cell vectors found.&#34;
            )

        sc_vec = np.array(sc_vec)
        self.sc_vec = np.array(sc_vec)
        svtuple = (tuple(s) for s in sc_vec)
        self.sc_vec_dict = dict(zip(svtuple, range(sc_vec.shape[0])))

    def get_R(self):
        return self.sc_vec

    @property
    def R_sc(self):
        return self.sc_vec

    def build_supercell_lattice(self, cell):
        cell = np.array(cell)
        if len(cell.flatten()) == 3:
            cell = np.diag(cell)
        return np.dot(self.sc_matrix, cell)

    def map_positions_to_supercell(self, positions, return_R=False):
        &#34;&#34;&#34;
        pos -&gt; pos in supercell (reduced.)
        &#34;&#34;&#34;
        sc_pos = []
        sc_R = []
        for cur_sc_vec in self.sc_vec:  # go over all super-cell vectors
            for pos in positions:
                # shift orbital and compute coordinates in
                # reduced coordinates of super-cell
                sc_pos.append(self.to_red_sc(pos + cur_sc_vec))
                sc_R.append(cur_sc_vec)
        if return_R:
            return sc_pos, sc_R
        else:
            return sc_pos

    def replicate_invariant_quantities(self, q, return_R=False):
        &#34;&#34;&#34;
        translation invariant quantities. Like on-site energy of tight binding,
        chemical symbols, magnetic moments of spin.
        &#34;&#34;&#34;
        sc_q = []
        sc_R = []  # supercell R
        for cur_sc_vec in self.sc_vec:  # go over all super-cell vectors
            for qitem in q:
                sc_q.append(qitem)
                sc_R.append(cur_sc_vec)
        if return_R:
            return sc_q, sc_R
        else:
            return sc_q

    def apply_kpoint_phase(self, x, kpt, phase=0.0, real=False):
        &#34;&#34;&#34;
        x is a vector of quantities inside the primitive cell. 
        qpoint is the wavevector
        phase
        x_sc= x * exp(i(qR + phase))

        Note: if x is a 2D m*n array, the first m*n block is the primitive cell.
        [block1, block2, block3, ... block_ncell]
        &#34;&#34;&#34;
        factor = self.phase_factor(kpt, phase=phase)
        ret = np.kron(factor, x)
        if real:
            ret = np.real(ret)
        return ret

    def Rvector_for_each_element(self, n_ind=1):
        &#34;&#34;&#34;
        repeat the R_sc vectors.
        &#34;&#34;&#34;
        return np.kron(self.sc_vec, np.ones((n_ind, 1)))

    def map_indices_to_supercell(self, indices, n_ind=None):
        &#34;&#34;&#34;
        Note that the number of indices could be inequal to the repeat period.
        e.g. for n_orb of orbitals, the indices of atoms iatom for each orbital.
        In that case, in the second unit cell (c=1 here), iatom-&gt; iatom+n_ind,
        where n_ind=natoms in primitive cell.
        &#34;&#34;&#34;
        sc_ind = []
        if n_ind is None:
            n_ind = len(indices)
        for c, cur_sc_vec in enumerate(
                self.sc_vec):  # go over all super-cell vectors
            for ind in indices:
                sc_ind.append(ind + c * n_ind)
        return sc_ind

    @lru_cache(maxsize=5000)
    def _sc_R_to_pair_ind(self, R_plus_Rv):
        &#34;&#34;&#34;
        R: initial R vector (e.g. R in (i, jR) pair)
        Rv: translation vector. (e.g. for Rv in self.sc_vec)

        Returns:
        sc_part: R in
        pair_ind:
        &#34;&#34;&#34;
        R_plus_Rv = np.asarray(R_plus_Rv)
        sc_part = np.floor(self.to_red_sc(R_plus_Rv))  # round down!
        sc_part = np.array(sc_part, dtype=int)
        # find remaining vector in the original reduced coordinates
        orig_part = R_plus_Rv - np.dot(sc_part, self.sc_matrix)
        pair_ind1 = self.sc_vec_dict[tuple(orig_part)]
        return sc_part, pair_ind1

    def sc_jR_to_scjR(self, j, R, Rv, n_basis):
        &#34;&#34;&#34;
        (j, R) in primitive cell to (j&#39;, R&#39;) in supercell.
        &#34;&#34;&#34;
        Rprim, pair_ind = self._sc_R_to_pair_ind(
            tuple(np.array(R) + np.array(Rv)))
        return j + pair_ind * n_basis, tuple(Rprim)

    def sc_i_to_sci(self, i, ind_Rv, n_basis):
        return i + ind_Rv * n_basis

    def sc_ijR_only(self, i, j, R, n_basis):
        ret = []
        for c, cur_sc_vec in enumerate(
                self.sc_vec):  # go over all super-cell vectors
            sc_part, pair_ind = self._sc_R_to_pair_ind(tuple(R + cur_sc_vec))
            sc_i = i + c * n_basis
            sc_j = j + pair_ind * n_basis
            ret.append((sc_i, sc_j, tuple(sc_part)))
        return ret

    def sc_jR(self, jlist, Rjlist, n_basis):
        sc_jlist = []
        sc_Rjlist = []
        for c, cur_sc_vec in enumerate(
                self.sc_vec):  # go over all super-cell vectors
            # for i , j, ind_R, val in
            for j, Rj in zip(jlist, Rjlist):
                sc_part, pair_ind = self._sc_R_to_pair_ind(
                    tuple(Rj + cur_sc_vec))
                sc_j = j + pair_ind * n_basis
                sc_jlist.append(sc_j)
                sc_Rjlist.append(tuple(sc_part))
        return sc_jlist, sc_Rjlist

    def map_terms_to_supercell(self, terms, n_basis):
        &#34;&#34;&#34;
        # TODO very slow when supercell is large, should improve it.
        map Val(i, j, R) which is a funciton of (R+rj-ri) to supercell.
        e.g. hopping in Tight binding. exchange in heisenberg model,...
        Args:
        ========================
        terms: either list of [i, j, R, val] or  dict{(i,j, R): val}
        pos: reduced positions in the unit cell.
        Returns:
        =======================
        &#34;&#34;&#34;
        ret_dict = OrderedDict()
        for c, cur_sc_vec in enumerate(
                self.sc_vec):  # go over all super-cell vectors
            # for i , j, ind_R, val in
            for (i, j, ind_R), val in terms.items():
                sc_part, pair_ind = self._sc_R_to_pair_ind(
                    tuple(ind_R + cur_sc_vec))
                # index of &#34;from&#34; and &#34;to&#34; hopping indices
                sc_i = i + c * n_basis
                sc_j = j + pair_ind * n_basis

                # hi = self._hoppings[h][1] + c * self._norb
                # hj = self._hoppings[h][2] + pair_ind * self._norb
                ret_dict[(sc_i, sc_j, tuple(sc_part))] = val
        return ret_dict

    def sc_Rlist_HR(self, Rlist, HR, n_basis):
        &#34;&#34;&#34;
        terms: H[R][i,j] = val
        ========================
        terms: either list of [i, j, R, val] or  dict{(i,j, R): val}
        pos: reduced positions in the unit cell.
        Returns:
        =======================
        &#34;&#34;&#34;
        sc_Rlist = []
        sc_HR = []
        for c, cur_sc_vec in enumerate(
                self.sc_vec):  # go over all super-cell vectors
            # for i , j, ind_R, val in
            for iR, R in enumerate(Rlist):
                H = HR[iR]
                sc_part, pair_ind = self._sc_R_to_pair_ind(
                    tuple(R + cur_sc_vec))
                sc_Rlist.append(sc_part)
                sc_val = np.zeros((n_basis * self.ncell, n_basis * self.ncell),
                                  dtype=HR.dtype)
                for i in range(n_basis):
                    for j in range(n_basis):
                        sc_i = i + c * n_basis
                        sc_j = j + pair_ind * n_basis
                        sc_val[sc_i, sc_j] = H[i, j]
                sc_HR.append(sc_val)
        return np.array(sc_Rlist, dtype=int), np.array(sc_HR)

    def sc_RHdict(self, RHdict, n_basis):
        &#34;&#34;&#34;
        terms: H[R][i,j] = val
        ========================
        terms: either list of [i, j, R, val] or  dict{(i,j, R): val}
        pos: reduced positions in the unit cell.
        Returns:
        =======================
        &#34;&#34;&#34;
        sc_RHdict = defaultdict(lambda: np.zeros(
            (n_basis * self.ncell, n_basis * self.ncell), dtype=H.dtype))
        for c, cur_sc_vec in enumerate(
                self.sc_vec):  # go over all super-cell vectors
            for R, H in RHdict.items():
                sc_part, pair_ind = self._sc_R_to_pair_ind(
                    tuple(R + cur_sc_vec))
                ii = c * n_basis
                jj = pair_ind * n_basis
                sc_RHdict[tuple(sc_part)][ii:ii + n_basis,
                                          jj:jj + n_basis] += H
        return sc_RHdict

    def sc_RHdict_notrans(self, RHdict, n_basis, Rshift=(0, 0, 0)):
        sc_RHdict = defaultdict(lambda: np.zeros(
            (n_basis * self.ncell, n_basis * self.ncell), dtype=H.dtype))
        cur_sc_vec = np.array(Rshift)
        for R, H in RHdict.items():
            sc_part, pair_ind = self._sc_R_to_pair_ind(
                tuple(np.array(R) + cur_sc_vec))
            c = self.sc_vec_dict[Rshift]
            ii = c * n_basis
            jj = pair_ind * n_basis
            sc_RHdict[tuple(sc_part)][ii:ii + n_basis, jj:jj + n_basis] += H
        return sc_RHdict

    def sc_H_RpRk_notrans(self, Rplist, Rklist, n_basis, Rpprime, H):
        &#34;&#34;&#34;
        For a given perturbation at Rp&#39;,
        &lt;Rm|Rp&#39;=Rp+Rm|Rk+Rm&gt;
        =H(Rp,Rk)=&lt;0|Rp|Rk&gt; is a matrix of nbasis*nbasis
        First: Rm = Rp&#39;-Rp, Rk+Rm = Rp&#39;-Rp+Rm
        Input: Rplist, Rklist, H
        H: [iRg, iRk, ibasis, ibasis]
        &#34;&#34;&#34;
        sc_RHdict = defaultdict(lambda: np.zeros(
            (n_basis * self.ncell, n_basis * self.ncell), dtype=H.dtype))
        for iRp, Rp in enumerate(Rplist):
            Rm = np.array(Rpprime) - np.array(Rp)

            sc_part_i, pair_ind_i = self._sc_R_to_pair_ind(tuple(np.array(Rm)))
            ii = pair_ind_i * n_basis
            if tuple(sc_part_i) == (0, 0, 0):
                for iRk, Rk in enumerate(Rklist):
                    sc_part_j, pair_ind_j = self._sc_R_to_pair_ind(
                        tuple(np.array(Rk) + np.array(Rm)))
                    jj = pair_ind_j * n_basis
                    sc_RHdict[tuple(sc_part_j)][ii:ii + n_basis, jj:jj +
                                                n_basis] += H[iRp, iRk, :, :]
                # elif tuple(sc_part_j) == (0, 0, 0):
                #    sc_RHdict[tuple(-sc_part_j)][jj:jj + n_basis,
                #                                 ii:ii + n_basis] += H[iRp, iRk, :, :].T.conj()

        return sc_RHdict

    def build_supercell_atoms(self, atoms):
        &#34;&#34;&#34;
        This function is compatible with ase.build.make_supercell.
        They should produce the same result.
        &#34;&#34;&#34;
        sc_cell = self.sc_cell(atoms.get_cell())
        sc_pos = self.sc_pos(atoms.get_scaled_positions())
        sc_numbers = self.sc_trans_invariant(atoms.get_atomic_numbers())
        sc_magmoms = self.sc_trans_invariant(
            atoms.get_initial_magnetic_moments())
        return Atoms(cell=sc_cell,
                     scaled_positions=sc_pos,
                     numbers=sc_numbers,
                     magmoms=sc_magmoms)

    def phase_factor(self, qpoint, phase=0, real=True):
        f = np.exp(2j * np.pi * np.einsum(&#39;i, ji -&gt; j&#39;, qpoint, self.sc_vec) +
                   1j * phase)
        if real:
            f = np.real(f)
        return f

    def modulation_function_R(self, func):
        return [func(R) for R in self.R_sc]

    def _make_translate_maps(positions, basis, sc_mat, tol_r=1e-4):
        &#34;&#34;&#34;
        find the mapping between supercell and translated cell.
        Returns:
        ===============
        A N * nbasis array.
        index[i] is the mapping from supercell to translated supercell so that
        T(r_i) psi = psi[indices[i]].

        &#34;&#34;&#34;
        a1 = Atoms(symbols=&#39;H&#39;, positions=[(0, 0, 0)], cell=[1, 1, 1])
        sc = make_supercell(a1, self._scmat)
        rs = sc.get_scaled_positions()

        indices = np.zeros([len(rs), len(positions)], dtype=&#39;int32&#39;)
        for i, ri in enumerate(rs):
            inds = []
            Tpositions = positions + np.array(ri)
            for i_basis, pos in enumerate(positions):
                for j_basis, Tpos in enumerate(Tpositions):
                    dpos = Tpos - pos
                    if close_to_int(dpos, tol_r) and (self._basis[i_basis]
                                                      == self._basis[j_basis]):
                        indices[i, j_basis] = i_basis

        self._trans_rs = rs
        self._trans_indices = indices</code></pre>
</details>
<div class="desc"><p>a helper class for making supercells.
sc_matrix, supercell matrix. sc_matrix .dot. unitcell = supercell</p></div>
<h3>Instance variables</h3>
<dl>
<dt id="supercell.SupercellBuilder.R_sc"><code class="name">prop <span class="ident">R_sc</span></code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">@property
def R_sc(self):
    return self.sc_vec</code></pre>
</details>
<div class="desc"></div>
</dd>
</dl>
<h3>Methods</h3>
<dl>
<dt id="supercell.SupercellBuilder.Rvector_for_each_element"><code class="name flex">
<span>def <span class="ident">Rvector_for_each_element</span></span>(<span>self, n_ind=1)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def Rvector_for_each_element(self, n_ind=1):
    &#34;&#34;&#34;
    repeat the R_sc vectors.
    &#34;&#34;&#34;
    return np.kron(self.sc_vec, np.ones((n_ind, 1)))</code></pre>
</details>
<div class="desc"><p>repeat the R_sc vectors.</p></div>
</dd>
<dt id="supercell.SupercellBuilder.apply_kpoint_phase"><code class="name flex">
<span>def <span class="ident">apply_kpoint_phase</span></span>(<span>self, x, kpt, phase=0.0, real=False)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def apply_kpoint_phase(self, x, kpt, phase=0.0, real=False):
    &#34;&#34;&#34;
    x is a vector of quantities inside the primitive cell. 
    qpoint is the wavevector
    phase
    x_sc= x * exp(i(qR + phase))

    Note: if x is a 2D m*n array, the first m*n block is the primitive cell.
    [block1, block2, block3, ... block_ncell]
    &#34;&#34;&#34;
    factor = self.phase_factor(kpt, phase=phase)
    ret = np.kron(factor, x)
    if real:
        ret = np.real(ret)
    return ret</code></pre>
</details>
<div class="desc"><p>x is a vector of quantities inside the primitive cell.
qpoint is the wavevector
phase
x_sc= x * exp(i(qR + phase))</p>
<p>Note: if x is a 2D m<em>n array, the first m</em>n block is the primitive cell.
[block1, block2, block3, &hellip; block_ncell]</p></div>
</dd>
<dt id="supercell.SupercellBuilder.build_sc_vec"><code class="name flex">
<span>def <span class="ident">build_sc_vec</span></span>(<span>self)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def build_sc_vec(self):
    eps_shift = np.sqrt(
        2.0) * 1.0E-8  # shift of the grid, so to avoid double counting
    #max_R = np.max(np.abs(self.sc_matrix)) * 3
    if self.center:
        minr = -0.5
        maxr = 0.5
    else:
        minr = 0.0
        maxr = 1.0
    sc_vec = []
    newcell = self.sc_matrix
    scorners_newcell = np.array([[0., 0., 0.], [0., 0., 1.], [0., 1., 0.],
                                 [0., 1., 1.], [1., 0., 0.], [1., 0., 1.],
                                 [1., 1., 0.], [1., 1., 1.]])
    corners = np.dot(scorners_newcell - self.shift, newcell)
    scorners = corners
    #rep = np.ceil(scorners.ptp(axis=0)).astype(&#39;int&#39;) + 1
    minrep = np.ceil(np.min(scorners, axis=0)).astype(&#39;int&#39;)
    maxrep = np.ceil(np.max(scorners, axis=0)).astype(&#39;int&#39;) + 1

    # sc_vec: supercell vector (map atom from unit cell to supercell)
    # for vec in product(range(rep[0]), range(rep[1]), range(rep[2])):
    for vec in product(range(minrep[0], maxrep[0]),
                       range(minrep[1], maxrep[1]),
                       range(minrep[2], maxrep[2])):
        # compute reduced coordinates of this candidate vector in the super-cell frame
        tmp_red = self.to_red_sc(vec)
        # check if in the interior
        if (not (tmp_red &lt;= -eps_shift).any()) and (
                not (tmp_red &gt; 1.0 - eps_shift).any()):
            sc_vec.append(np.array(vec))

    # number of times unit cell is repeated in the super-cell
    num_sc = len(sc_vec)

    # check that found enough super-cell vectors
    if int(round(np.abs(np.linalg.det(self.sc_matrix)))) != num_sc:
        raise Exception(
            &#34;\n\nSuper-cell generation failed! Wrong number of super-cell vectors found.&#34;
        )

    sc_vec = np.array(sc_vec)
    self.sc_vec = np.array(sc_vec)
    svtuple = (tuple(s) for s in sc_vec)
    self.sc_vec_dict = dict(zip(svtuple, range(sc_vec.shape[0])))</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.build_supercell_atoms"><code class="name flex">
<span>def <span class="ident">build_supercell_atoms</span></span>(<span>self, atoms)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def build_supercell_atoms(self, atoms):
    &#34;&#34;&#34;
    This function is compatible with ase.build.make_supercell.
    They should produce the same result.
    &#34;&#34;&#34;
    sc_cell = self.sc_cell(atoms.get_cell())
    sc_pos = self.sc_pos(atoms.get_scaled_positions())
    sc_numbers = self.sc_trans_invariant(atoms.get_atomic_numbers())
    sc_magmoms = self.sc_trans_invariant(
        atoms.get_initial_magnetic_moments())
    return Atoms(cell=sc_cell,
                 scaled_positions=sc_pos,
                 numbers=sc_numbers,
                 magmoms=sc_magmoms)</code></pre>
</details>
<div class="desc"><p>This function is compatible with ase.build.make_supercell.
They should produce the same result.</p></div>
</dd>
<dt id="supercell.SupercellBuilder.build_supercell_lattice"><code class="name flex">
<span>def <span class="ident">build_supercell_lattice</span></span>(<span>self, cell)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def build_supercell_lattice(self, cell):
    cell = np.array(cell)
    if len(cell.flatten()) == 3:
        cell = np.diag(cell)
    return np.dot(self.sc_matrix, cell)</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.get_R"><code class="name flex">
<span>def <span class="ident">get_R</span></span>(<span>self)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def get_R(self):
    return self.sc_vec</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.map_indices_to_supercell"><code class="name flex">
<span>def <span class="ident">map_indices_to_supercell</span></span>(<span>self, indices, n_ind=None)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def map_indices_to_supercell(self, indices, n_ind=None):
    &#34;&#34;&#34;
    Note that the number of indices could be inequal to the repeat period.
    e.g. for n_orb of orbitals, the indices of atoms iatom for each orbital.
    In that case, in the second unit cell (c=1 here), iatom-&gt; iatom+n_ind,
    where n_ind=natoms in primitive cell.
    &#34;&#34;&#34;
    sc_ind = []
    if n_ind is None:
        n_ind = len(indices)
    for c, cur_sc_vec in enumerate(
            self.sc_vec):  # go over all super-cell vectors
        for ind in indices:
            sc_ind.append(ind + c * n_ind)
    return sc_ind</code></pre>
</details>
<div class="desc"><p>Note that the number of indices could be inequal to the repeat period.
e.g. for n_orb of orbitals, the indices of atoms iatom for each orbital.
In that case, in the second unit cell (c=1 here), iatom-&gt; iatom+n_ind,
where n_ind=natoms in primitive cell.</p></div>
</dd>
<dt id="supercell.SupercellBuilder.map_positions_to_supercell"><code class="name flex">
<span>def <span class="ident">map_positions_to_supercell</span></span>(<span>self, positions, return_R=False)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def map_positions_to_supercell(self, positions, return_R=False):
    &#34;&#34;&#34;
    pos -&gt; pos in supercell (reduced.)
    &#34;&#34;&#34;
    sc_pos = []
    sc_R = []
    for cur_sc_vec in self.sc_vec:  # go over all super-cell vectors
        for pos in positions:
            # shift orbital and compute coordinates in
            # reduced coordinates of super-cell
            sc_pos.append(self.to_red_sc(pos + cur_sc_vec))
            sc_R.append(cur_sc_vec)
    if return_R:
        return sc_pos, sc_R
    else:
        return sc_pos</code></pre>
</details>
<div class="desc"><p>pos -&gt; pos in supercell (reduced.)</p></div>
</dd>
<dt id="supercell.SupercellBuilder.map_terms_to_supercell"><code class="name flex">
<span>def <span class="ident">map_terms_to_supercell</span></span>(<span>self, terms, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def map_terms_to_supercell(self, terms, n_basis):
    &#34;&#34;&#34;
    # TODO very slow when supercell is large, should improve it.
    map Val(i, j, R) which is a funciton of (R+rj-ri) to supercell.
    e.g. hopping in Tight binding. exchange in heisenberg model,...
    Args:
    ========================
    terms: either list of [i, j, R, val] or  dict{(i,j, R): val}
    pos: reduced positions in the unit cell.
    Returns:
    =======================
    &#34;&#34;&#34;
    ret_dict = OrderedDict()
    for c, cur_sc_vec in enumerate(
            self.sc_vec):  # go over all super-cell vectors
        # for i , j, ind_R, val in
        for (i, j, ind_R), val in terms.items():
            sc_part, pair_ind = self._sc_R_to_pair_ind(
                tuple(ind_R + cur_sc_vec))
            # index of &#34;from&#34; and &#34;to&#34; hopping indices
            sc_i = i + c * n_basis
            sc_j = j + pair_ind * n_basis

            # hi = self._hoppings[h][1] + c * self._norb
            # hj = self._hoppings[h][2] + pair_ind * self._norb
            ret_dict[(sc_i, sc_j, tuple(sc_part))] = val
    return ret_dict</code></pre>
</details>
<div class="desc"><h1 id="todo-very-slow-when-supercell-is-large-should-improve-it">TODO very slow when supercell is large, should improve it.</h1>
<p>map Val(i, j, R) which is a funciton of (R+rj-ri) to supercell.
e.g. hopping in Tight binding. exchange in heisenberg model,&hellip;
Args:
========================
terms: either list of [i, j, R, val] or
dict{(i,j, R): val}
pos: reduced positions in the unit cell.
Returns:
=======================</p></div>
</dd>
<dt id="supercell.SupercellBuilder.modulation_function_R"><code class="name flex">
<span>def <span class="ident">modulation_function_R</span></span>(<span>self, func)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def modulation_function_R(self, func):
    return [func(R) for R in self.R_sc]</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.phase_factor"><code class="name flex">
<span>def <span class="ident">phase_factor</span></span>(<span>self, qpoint, phase=0, real=True)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def phase_factor(self, qpoint, phase=0, real=True):
    f = np.exp(2j * np.pi * np.einsum(&#39;i, ji -&gt; j&#39;, qpoint, self.sc_vec) +
               1j * phase)
    if real:
        f = np.real(f)
    return f</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.replicate_invariant_quantities"><code class="name flex">
<span>def <span class="ident">replicate_invariant_quantities</span></span>(<span>self, q, return_R=False)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def replicate_invariant_quantities(self, q, return_R=False):
    &#34;&#34;&#34;
    translation invariant quantities. Like on-site energy of tight binding,
    chemical symbols, magnetic moments of spin.
    &#34;&#34;&#34;
    sc_q = []
    sc_R = []  # supercell R
    for cur_sc_vec in self.sc_vec:  # go over all super-cell vectors
        for qitem in q:
            sc_q.append(qitem)
            sc_R.append(cur_sc_vec)
    if return_R:
        return sc_q, sc_R
    else:
        return sc_q</code></pre>
</details>
<div class="desc"><p>translation invariant quantities. Like on-site energy of tight binding,
chemical symbols, magnetic moments of spin.</p></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_H_RpRk_notrans"><code class="name flex">
<span>def <span class="ident">sc_H_RpRk_notrans</span></span>(<span>self, Rplist, Rklist, n_basis, Rpprime, H)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_H_RpRk_notrans(self, Rplist, Rklist, n_basis, Rpprime, H):
    &#34;&#34;&#34;
    For a given perturbation at Rp&#39;,
    &lt;Rm|Rp&#39;=Rp+Rm|Rk+Rm&gt;
    =H(Rp,Rk)=&lt;0|Rp|Rk&gt; is a matrix of nbasis*nbasis
    First: Rm = Rp&#39;-Rp, Rk+Rm = Rp&#39;-Rp+Rm
    Input: Rplist, Rklist, H
    H: [iRg, iRk, ibasis, ibasis]
    &#34;&#34;&#34;
    sc_RHdict = defaultdict(lambda: np.zeros(
        (n_basis * self.ncell, n_basis * self.ncell), dtype=H.dtype))
    for iRp, Rp in enumerate(Rplist):
        Rm = np.array(Rpprime) - np.array(Rp)

        sc_part_i, pair_ind_i = self._sc_R_to_pair_ind(tuple(np.array(Rm)))
        ii = pair_ind_i * n_basis
        if tuple(sc_part_i) == (0, 0, 0):
            for iRk, Rk in enumerate(Rklist):
                sc_part_j, pair_ind_j = self._sc_R_to_pair_ind(
                    tuple(np.array(Rk) + np.array(Rm)))
                jj = pair_ind_j * n_basis
                sc_RHdict[tuple(sc_part_j)][ii:ii + n_basis, jj:jj +
                                            n_basis] += H[iRp, iRk, :, :]
            # elif tuple(sc_part_j) == (0, 0, 0):
            #    sc_RHdict[tuple(-sc_part_j)][jj:jj + n_basis,
            #                                 ii:ii + n_basis] += H[iRp, iRk, :, :].T.conj()

    return sc_RHdict</code></pre>
</details>
<div class="desc"><p>For a given perturbation at Rp',
<Rm|Rp'=Rp+Rm|Rk+Rm>
=H(Rp,Rk)=&lt;0|Rp|Rk&gt; is a matrix of nbasis*nbasis
First: Rm = Rp'-Rp, Rk+Rm = Rp'-Rp+Rm
Input: Rplist, Rklist, H
H: [iRg, iRk, ibasis, ibasis]</p></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_RHdict"><code class="name flex">
<span>def <span class="ident">sc_RHdict</span></span>(<span>self, RHdict, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_RHdict(self, RHdict, n_basis):
    &#34;&#34;&#34;
    terms: H[R][i,j] = val
    ========================
    terms: either list of [i, j, R, val] or  dict{(i,j, R): val}
    pos: reduced positions in the unit cell.
    Returns:
    =======================
    &#34;&#34;&#34;
    sc_RHdict = defaultdict(lambda: np.zeros(
        (n_basis * self.ncell, n_basis * self.ncell), dtype=H.dtype))
    for c, cur_sc_vec in enumerate(
            self.sc_vec):  # go over all super-cell vectors
        for R, H in RHdict.items():
            sc_part, pair_ind = self._sc_R_to_pair_ind(
                tuple(R + cur_sc_vec))
            ii = c * n_basis
            jj = pair_ind * n_basis
            sc_RHdict[tuple(sc_part)][ii:ii + n_basis,
                                      jj:jj + n_basis] += H
    return sc_RHdict</code></pre>
</details>
<div class="desc"><h1 id="terms-hrij-val">terms: H[R][i,j] = val</h1>
<p>terms: either list of [i, j, R, val] or
dict{(i,j, R): val}
pos: reduced positions in the unit cell.
Returns:
=======================</p></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_RHdict_notrans"><code class="name flex">
<span>def <span class="ident">sc_RHdict_notrans</span></span>(<span>self, RHdict, n_basis, Rshift=(0, 0, 0))</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_RHdict_notrans(self, RHdict, n_basis, Rshift=(0, 0, 0)):
    sc_RHdict = defaultdict(lambda: np.zeros(
        (n_basis * self.ncell, n_basis * self.ncell), dtype=H.dtype))
    cur_sc_vec = np.array(Rshift)
    for R, H in RHdict.items():
        sc_part, pair_ind = self._sc_R_to_pair_ind(
            tuple(np.array(R) + cur_sc_vec))
        c = self.sc_vec_dict[Rshift]
        ii = c * n_basis
        jj = pair_ind * n_basis
        sc_RHdict[tuple(sc_part)][ii:ii + n_basis, jj:jj + n_basis] += H
    return sc_RHdict</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_Rlist_HR"><code class="name flex">
<span>def <span class="ident">sc_Rlist_HR</span></span>(<span>self, Rlist, HR, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_Rlist_HR(self, Rlist, HR, n_basis):
    &#34;&#34;&#34;
    terms: H[R][i,j] = val
    ========================
    terms: either list of [i, j, R, val] or  dict{(i,j, R): val}
    pos: reduced positions in the unit cell.
    Returns:
    =======================
    &#34;&#34;&#34;
    sc_Rlist = []
    sc_HR = []
    for c, cur_sc_vec in enumerate(
            self.sc_vec):  # go over all super-cell vectors
        # for i , j, ind_R, val in
        for iR, R in enumerate(Rlist):
            H = HR[iR]
            sc_part, pair_ind = self._sc_R_to_pair_ind(
                tuple(R + cur_sc_vec))
            sc_Rlist.append(sc_part)
            sc_val = np.zeros((n_basis * self.ncell, n_basis * self.ncell),
                              dtype=HR.dtype)
            for i in range(n_basis):
                for j in range(n_basis):
                    sc_i = i + c * n_basis
                    sc_j = j + pair_ind * n_basis
                    sc_val[sc_i, sc_j] = H[i, j]
            sc_HR.append(sc_val)
    return np.array(sc_Rlist, dtype=int), np.array(sc_HR)</code></pre>
</details>
<div class="desc"><h1 id="terms-hrij-val">terms: H[R][i,j] = val</h1>
<p>terms: either list of [i, j, R, val] or
dict{(i,j, R): val}
pos: reduced positions in the unit cell.
Returns:
=======================</p></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_i_to_sci"><code class="name flex">
<span>def <span class="ident">sc_i_to_sci</span></span>(<span>self, i, ind_Rv, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_i_to_sci(self, i, ind_Rv, n_basis):
    return i + ind_Rv * n_basis</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_ijR_only"><code class="name flex">
<span>def <span class="ident">sc_ijR_only</span></span>(<span>self, i, j, R, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_ijR_only(self, i, j, R, n_basis):
    ret = []
    for c, cur_sc_vec in enumerate(
            self.sc_vec):  # go over all super-cell vectors
        sc_part, pair_ind = self._sc_R_to_pair_ind(tuple(R + cur_sc_vec))
        sc_i = i + c * n_basis
        sc_j = j + pair_ind * n_basis
        ret.append((sc_i, sc_j, tuple(sc_part)))
    return ret</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_jR"><code class="name flex">
<span>def <span class="ident">sc_jR</span></span>(<span>self, jlist, Rjlist, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_jR(self, jlist, Rjlist, n_basis):
    sc_jlist = []
    sc_Rjlist = []
    for c, cur_sc_vec in enumerate(
            self.sc_vec):  # go over all super-cell vectors
        # for i , j, ind_R, val in
        for j, Rj in zip(jlist, Rjlist):
            sc_part, pair_ind = self._sc_R_to_pair_ind(
                tuple(Rj + cur_sc_vec))
            sc_j = j + pair_ind * n_basis
            sc_jlist.append(sc_j)
            sc_Rjlist.append(tuple(sc_part))
    return sc_jlist, sc_Rjlist</code></pre>
</details>
<div class="desc"></div>
</dd>
<dt id="supercell.SupercellBuilder.sc_jR_to_scjR"><code class="name flex">
<span>def <span class="ident">sc_jR_to_scjR</span></span>(<span>self, j, R, Rv, n_basis)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def sc_jR_to_scjR(self, j, R, Rv, n_basis):
    &#34;&#34;&#34;
    (j, R) in primitive cell to (j&#39;, R&#39;) in supercell.
    &#34;&#34;&#34;
    Rprim, pair_ind = self._sc_R_to_pair_ind(
        tuple(np.array(R) + np.array(Rv)))
    return j + pair_ind * n_basis, tuple(Rprim)</code></pre>
</details>
<div class="desc"><p>(j, R) in primitive cell to (j', R') in supercell.</p></div>
</dd>
<dt id="supercell.SupercellBuilder.to_red_sc"><code class="name flex">
<span>def <span class="ident">to_red_sc</span></span>(<span>self, x)</span>
</code></dt>
<dd>
<details class="source">
<summary>
<span>Expand source code</span>
</summary>
<pre><code class="python">def to_red_sc(self, x):
    return np.dot(self.inv_scmat, x) + self.shift</code></pre>
</details>
<div class="desc"></div>
</dd>
</dl>
</dd>
</dl>
</section>
</article>
<nav id="sidebar">
<div class="toc">
<ul></ul>
</div>
<ul id="index">
<li><h3><a href="#header-functions">Functions</a></h3>
<ul class="">
<li><code><a title="supercell.close_to_int" href="#supercell.close_to_int">close_to_int</a></code></li>
<li><code><a title="supercell.find_primitive_cell" href="#supercell.find_primitive_cell">find_primitive_cell</a></code></li>
<li><code><a title="supercell.map_to_primitive" href="#supercell.map_to_primitive">map_to_primitive</a></code></li>
<li><code><a title="supercell.test" href="#supercell.test">test</a></code></li>
<li><code><a title="supercell.test_find_primtive_cell" href="#supercell.test_find_primtive_cell">test_find_primtive_cell</a></code></li>
</ul>
</li>
<li><h3><a href="#header-classes">Classes</a></h3>
<ul>
<li>
<h4><code><a title="supercell.SupercellBuilder" href="#supercell.SupercellBuilder">SupercellBuilder</a></code></h4>
<ul class="">
<li><code><a title="supercell.SupercellBuilder.R_sc" href="#supercell.SupercellBuilder.R_sc">R_sc</a></code></li>
<li><code><a title="supercell.SupercellBuilder.Rvector_for_each_element" href="#supercell.SupercellBuilder.Rvector_for_each_element">Rvector_for_each_element</a></code></li>
<li><code><a title="supercell.SupercellBuilder.apply_kpoint_phase" href="#supercell.SupercellBuilder.apply_kpoint_phase">apply_kpoint_phase</a></code></li>
<li><code><a title="supercell.SupercellBuilder.build_sc_vec" href="#supercell.SupercellBuilder.build_sc_vec">build_sc_vec</a></code></li>
<li><code><a title="supercell.SupercellBuilder.build_supercell_atoms" href="#supercell.SupercellBuilder.build_supercell_atoms">build_supercell_atoms</a></code></li>
<li><code><a title="supercell.SupercellBuilder.build_supercell_lattice" href="#supercell.SupercellBuilder.build_supercell_lattice">build_supercell_lattice</a></code></li>
<li><code><a title="supercell.SupercellBuilder.get_R" href="#supercell.SupercellBuilder.get_R">get_R</a></code></li>
<li><code><a title="supercell.SupercellBuilder.map_indices_to_supercell" href="#supercell.SupercellBuilder.map_indices_to_supercell">map_indices_to_supercell</a></code></li>
<li><code><a title="supercell.SupercellBuilder.map_positions_to_supercell" href="#supercell.SupercellBuilder.map_positions_to_supercell">map_positions_to_supercell</a></code></li>
<li><code><a title="supercell.SupercellBuilder.map_terms_to_supercell" href="#supercell.SupercellBuilder.map_terms_to_supercell">map_terms_to_supercell</a></code></li>
<li><code><a title="supercell.SupercellBuilder.modulation_function_R" href="#supercell.SupercellBuilder.modulation_function_R">modulation_function_R</a></code></li>
<li><code><a title="supercell.SupercellBuilder.phase_factor" href="#supercell.SupercellBuilder.phase_factor">phase_factor</a></code></li>
<li><code><a title="supercell.SupercellBuilder.replicate_invariant_quantities" href="#supercell.SupercellBuilder.replicate_invariant_quantities">replicate_invariant_quantities</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_H_RpRk_notrans" href="#supercell.SupercellBuilder.sc_H_RpRk_notrans">sc_H_RpRk_notrans</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_RHdict" href="#supercell.SupercellBuilder.sc_RHdict">sc_RHdict</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_RHdict_notrans" href="#supercell.SupercellBuilder.sc_RHdict_notrans">sc_RHdict_notrans</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_Rlist_HR" href="#supercell.SupercellBuilder.sc_Rlist_HR">sc_Rlist_HR</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_i_to_sci" href="#supercell.SupercellBuilder.sc_i_to_sci">sc_i_to_sci</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_ijR_only" href="#supercell.SupercellBuilder.sc_ijR_only">sc_ijR_only</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_jR" href="#supercell.SupercellBuilder.sc_jR">sc_jR</a></code></li>
<li><code><a title="supercell.SupercellBuilder.sc_jR_to_scjR" href="#supercell.SupercellBuilder.sc_jR_to_scjR">sc_jR_to_scjR</a></code></li>
<li><code><a title="supercell.SupercellBuilder.to_red_sc" href="#supercell.SupercellBuilder.to_red_sc">to_red_sc</a></code></li>
</ul>
</li>
</ul>
</li>
</ul>
</nav>
</main>
<footer id="footer">
<p>Generated by <a href="https://pdoc3.github.io/pdoc" title="pdoc: Python API documentation generator"><cite>pdoc</cite> 0.11.6</a>.</p>
</footer>
</body>
</html>
