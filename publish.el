(require 'ox-publish)

(setq org-publish-project-alist
      '(("post"
         :base-directory "./post/"
         :base-extension "org"
         :publishing-directory "./build/stage/post/"
         :recursive t
         :publishing-function org-html-publish-to-html
         :body-only t)))

(org-publish-all t)
