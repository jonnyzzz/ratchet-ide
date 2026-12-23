import com.intellij.codeInsight.completion.CompletionContributor;
import com.intellij.lang.LanguageStructureViewBuilder;
import com.intellij.lang.documentation.DocumentationProvider;
import com.intellij.lang.LanguageDocumentation;
import com.intellij.openapi.application.*;
import com.intellij.openapi.fileTypes.SyntaxHighlighterFactory;
import com.intellij.openapi.project.*;
import com.intellij.openapi.util.Computable;
import com.intellij.openapi.vfs.*;
import com.intellij.psi.*;
import com.intellij.psi.search.GlobalSearchScope;
import com.intellij.psi.search.searches.ReferencesSearch;
import com.intellij.psi.util.PsiTreeUtil;
import java.nio.file.*;
import java.util.*;

/** `ratchet-ide ratchetProbe <project> <file for the results>`: uses our bundled plugins on a small project, as the editor does. */
public class Probe implements ApplicationStarter {
  private final List<String> results = new ArrayList<>();
  private boolean failed = false;

  @Override public int getRequiredModality() { return NOT_IN_EDT; }

  @Override public void main(List<String> args) {
    Path out = Path.of(args.get(2));
    try { run(Path.of(args.get(1))); }
    catch (Throwable e) { failed = true; results.add("FAILED " + e); for (var at : e.getStackTrace()) results.add("  " + at); }
    try { Files.write(out, results); } catch (java.io.IOException e) { failed = true; }
    System.exit(failed ? 1 : 0);
  }

  private void check(String what, boolean ok, Object found) { failed |= !ok; results.add((ok ? "ok      " : "FAILED  ") + what + ": " + found); }

  private void run(Path root) throws Exception {
    Project project = ProjectUtil(root);
    DumbService.getInstance(project).waitForSmartMode();
    ReadAction.run(() -> {
      PsiFile code = file(project, root.resolve("src/main.rt")), proof = file(project, root.resolve("proofs/Main.antt")), blood = file(project, root.resolve("blood/main.blood"));
      check("language of .rt", code.getLanguage().getID().equals("Rattle"), code.getLanguage());
      check("language of .antt", proof.getLanguage().getID().equals("AnTT"), proof.getLanguage());
      check("language of .blood", blood.getLanguage().getID().equals("Blood"), blood.getLanguage());
      for (PsiFile file : List.of(code, proof, blood)) {
        check("no syntax errors in " + file.getName(), !PsiTreeUtil.hasErrorElements(file), PsiTreeUtil.findChildrenOfType(file, PsiErrorElement.class).size());
        var highlighter = SyntaxHighlighterFactory.getSyntaxHighlighter(file.getLanguage(), project, file.getVirtualFile());
        var lexer = highlighter.getHighlightingLexer(); var colors = new HashSet<String>();
        for (lexer.start(file.getText()); lexer.getTokenType() != null; lexer.advance())
          for (var key : highlighter.getTokenHighlights(lexer.getTokenType())) colors.add(key.getExternalName());
        check("colors in " + file.getName(), colors.size() >= 3, colors);
        check("structure view of " + file.getName(), LanguageStructureViewBuilder.getInstance().getStructureViewBuilder(file) != null, "");
      }
      for (PsiFile file : List.of(code, blood)) function(project, file);
    });
  }

  /** The function `add` of the file, and its call `add(1, 2)`. */
  private void function(Project project, PsiFile code) {
    String in = " in " + code.getName();
    int call = code.getText().indexOf("add(1"), definition = code.getText().indexOf("add(a");
    PsiReference reference = code.findReferenceAt(call);
    ResolveResult[] targets = reference instanceof PsiPolyVariantReference many ? many.multiResolve(false) : new ResolveResult[0];
    PsiElement target = targets.length == 1 ? targets[0].getElement() : null;
    check("go to the declaration of a function" + in, target != null && target.getTextOffset() == definition, target == null ? targets.length + " targets" : target.getTextOffset());
    if (target != null) {
      var usages = ReferencesSearch.search(target, GlobalSearchScope.projectScope(project)).findAll();
      check("find usages" + in, usages.stream().anyMatch(u -> u.getElement().getContainingFile().equals(code)), usages.size());
      String text = null;
      for (DocumentationProvider provider : LanguageDocumentation.INSTANCE.allForLanguage(code.getLanguage()))
        if (text == null) text = provider.generateDoc(target, code.findElementAt(call));
      check("documentation" + in, text != null && text.contains("add"), text == null ? "none" : text.length() + " characters");
    }
    check("completion" + in, !CompletionContributor.forLanguage(code.getLanguage()).isEmpty(), CompletionContributor.forLanguage(code.getLanguage()).size() + " contributors");
  }

  private static Project ProjectUtil(Path root) {
    return com.intellij.ide.impl.ProjectUtil.openOrImport(root, null, true);
  }

  private static PsiFile file(Project project, Path path) {
    VirtualFile file = Objects.requireNonNull(LocalFileSystem.getInstance().findFileByNioFile(path), path.toString());
    return Objects.requireNonNull(PsiManager.getInstance(project).findFile(file));
  }
}
