# The theme adds a version to the main.css link so browsers fetch new styles, but it
# looks in assets/_sass, which this site doesn't have, so the version never changed.
# Use the site's own stylesheet folder instead.
require "jekyll-cache-bust"

module Jekyll
  module CacheBust
    def bust_css_cache(file_name)
      CacheDigester.new(file_name: file_name, directory: "assets/css").digest!
    end
  end
end
