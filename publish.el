(require 'ox-publish)

(setq org-publish-project-alist
      '(("posts"
         :base-directory "./posts/"
         :base-extension "org"
         :publishing-directory "./build/stage/posts/"
         :recursive t
         :publishing-function org-html-publish-to-html
         :body-only t)))

(org-publish-all t)
