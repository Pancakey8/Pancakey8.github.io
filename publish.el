(require 'package)
(require 'package-vc)
(add-to-list 'package-archives
	     '("melpa" . "https://melpa.org/packages/") t)
(package-initialize)

(unless (package-installed-p 'htmlize)
  (package-refresh-contents)
  (package-install 'htmlize))

(require 'ox-publish)
(require 'htmlize)

(setq org-html-htmlize-output-type 'css)

(setq org-publish-project-alist
      '(("post"
         :base-directory "./post/"
         :base-extension "org"
         :publishing-directory "./build/stage/post/"
         :recursive t
         :publishing-function org-html-publish-to-html
         :body-only t)))

(org-publish-all t)
