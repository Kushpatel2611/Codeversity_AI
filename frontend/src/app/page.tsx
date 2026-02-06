"use client";

import { useState } from "react";
import { ArrowRight, Loader2, CheckCircle, AlertCircle, Copy, Trash2, Edit2, Check, X, RefreshCw } from "lucide-react";
import { analyzeUrl, generateImage, BrandData } from "@/lib/api";
import { cn } from "@/lib/utils";

interface Post {
  id: string;
  platform: "Twitter" | "LinkedIn" | "Instagram";
  content: string;
  status: "draft" | "approved";
  imageUrl?: string;
}

const VideoPreview = ({ brandName, color }: { brandName: string, color: string }) => (
  <div className="w-full h-full bg-slate-900 overflow-hidden relative flex items-center justify-center">
    <div className={`absolute w-32 h-32 rounded-full border-4 border-${color}-500 opacity-20 animate-[spin_8s_linear_infinite]`}></div>
    <div className={`absolute w-48 h-48 rounded-full border-2 border-${color}-400 opacity-10 animate-[spin_12s_linear_infinite_reverse]`}></div>
    <div className="text-center z-10 animate-[bounce_2s_infinite]">
      <h3 className={`text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-${color}-400 to-white`}>
        {brandName}
      </h3>
      <p className="text-xs text-white uppercase tracking-[0.5em] mt-2 animate-pulse">Coming Soon</p>
    </div>
    <div className="absolute inset-0 bg-gradient-to-t from-slate-900 via-transparent to-transparent"></div>
  </div>
);

export default function Home() {
  const [url, setUrl] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [brandData, setBrandData] = useState<BrandData | null>(null);

  // Post State
  const [posts, setPosts] = useState<Post[]>([]);
  const [editingId, setEditingId] = useState<string | null>(null);
  const [editContent, setEditContent] = useState("");
  const [selectedPlatform, setSelectedPlatform] = useState<"All" | "Twitter" | "LinkedIn" | "Instagram">("All");

  const generatePosts = (data: BrandData): Post[] => {
    const baseContent = `🚀 Elevate your brand with ${data.brand_name}! ${data.brand_name} specializes in ${data.key_offerings[0] || 'innovation'}.`;

    return [
      {
        id: Date.now().toString() + "-1",
        platform: "LinkedIn",
        content: `${baseContent} \n\nCheck us out at ${url}\n\n#Business #Growth #${data.brand_name.replace(/\s+/g, '')}`,
        status: "draft",
      },
      {
        id: Date.now().toString() + "-2",
        platform: "Twitter",
        content: `Discover ${data.brand_name}! 🌟 ${data.summary.slice(0, 50)}... #${data.brand_name.replace(/\s+/g, '')}`,
        status: "draft",
      },
      {
        id: Date.now().toString() + "-3",
        platform: "Instagram",
        content: `${baseContent}\n.\n.\n.\n#${data.brand_name.replace(/\s+/g, '')} #Innovation #Tech`,
        status: "draft",
      }
    ];
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!url) return;

    setIsLoading(true);
    setError(null);
    try {
      const data = await analyzeUrl(url);
      setBrandData(data);

      // Generate Image
      const img = await generateImage(data.brand_name, "Innovation for Everyone"); // Simple tagline

      const newPosts = generatePosts(data).map(p => ({
        ...p,
        imageUrl: img ? `data:image/png;base64,${img}` : undefined
      }));
      setPosts(newPosts);
    } catch (err: any) {
      setError(err.message || "Something went wrong");
    } finally {
      setIsLoading(false);
    }
  };

  const handleGenerateMore = () => {
    if (!brandData) return;
    const newPosts = generatePosts(brandData).map(p => ({ ...p, id: Date.now() + Math.random().toString() }));
    setPosts([...posts, ...newPosts]);
  };

  const handleDelete = (id: string) => {
    setPosts(posts.filter(p => p.id !== id));
  };

  const handleClearAll = () => {
    setPosts([]);
  };

  const handleApprove = (id: string) => {
    setPosts(posts.map(p => p.id === id ? { ...p, status: "approved" } : p));
  };

  const handleStartEdit = (post: Post) => {
    setEditingId(post.id);
    setEditContent(post.content);
  };

  const handleSaveEdit = () => {
    if (editingId) {
      setPosts(posts.map(p => p.id === editingId ? { ...p, content: editContent } : p));
      setEditingId(null);
      setEditContent("");
    }
  };

  const handleCancelEdit = () => {
    setEditingId(null);
    setEditContent("");
  };

  const handleCopy = (content: string) => {
    navigator.clipboard.writeText(content);
    // Could add a toast here
  };

  const filteredPosts = selectedPlatform === "All"
    ? posts
    : posts.filter(p => p.platform === selectedPlatform);

  if (brandData) {
    return (
      <div className="flex h-screen bg-slate-50 text-slate-900">
        {/* Sidebar */}
        <aside className="w-80 bg-white border-r border-gray-200 p-6 flex flex-col h-full overflow-y-auto">
          <h2 className="text-xl font-bold mb-6 text-slate-800">Brand Persona</h2>
          <div className="mb-6">
            <h3 className="text-xs font-bold text-gray-500 uppercase tracking-wider mb-2">Brand Name</h3>
            <p className="text-lg font-medium text-slate-900 break-words">{brandData.brand_name}</p>
          </div>
          <div className="mb-6">
            <h3 className="text-xs font-bold text-gray-500 uppercase tracking-wider mb-2">Summary</h3>
            <p className="text-sm text-slate-600 leading-relaxed">{brandData.summary}</p>
          </div>
          <div className="mb-6 flex-1">
            <h3 className="text-xs font-bold text-gray-500 uppercase tracking-wider mb-2">Key Offerings</h3>
            <ul className="space-y-3">
              {brandData.key_offerings.map((offering, i) => (
                <li key={i} className="text-sm text-slate-600 flex items-start gap-2">
                  <CheckCircle className="w-4 h-4 text-green-500 mt-0.5 shrink-0" />
                  <span>{offering}</span>
                </li>
              ))}
              {brandData.key_offerings.length === 0 && (
                <li className="text-sm text-gray-400 italic">No key offerings detected.</li>
              )}
            </ul>
          </div>
          <button
            onClick={() => setBrandData(null)}
            className="mt-6 w-full py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50 transition"
          >
            ← Analyze Another
          </button>
        </aside>

        {/* Main Content */}
        <main className="flex-1 p-8 overflow-y-auto">
          <header className="mb-8">
            <div className="flex justify-between items-center mb-6">
              <div>
                <h1 className="text-2xl font-bold text-slate-900">Generated Content</h1>
                <p className="text-slate-500">Review and approve your AI-generated posts.</p>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={handleClearAll}
                  className="px-4 py-2 bg-white border border-gray-300 text-gray-700 font-medium rounded-lg hover:bg-gray-50 transition shadow-sm flex items-center gap-2"
                  title="Clear all posts"
                >
                  <Trash2 className="w-4 h-4" /> Clear
                </button>
                <button
                  onClick={handleGenerateMore}
                  className="px-5 py-2.5 bg-blue-600 text-white font-medium rounded-lg hover:bg-blue-700 transition shadow-sm flex items-center gap-2"
                >
                  <RefreshCw className="w-4 h-4" />
                  Generate New
                </button>
              </div>
            </div>

            {/* Filter Tabs */}
            <div className="flex gap-2 border-b border-gray-200 pb-1">
              {(["All", "Twitter", "LinkedIn", "Instagram"] as const).map((platform) => (
                <button
                  key={platform}
                  onClick={() => setSelectedPlatform(platform)}
                  className={cn(
                    "px-4 py-2 text-sm font-medium rounded-t-lg transition relative bottom-[-1px]",
                    selectedPlatform === platform
                      ? "bg-white border border-gray-200 border-b-white text-blue-600"
                      : "text-gray-500 hover:text-gray-700 hover:bg-gray-50"
                  )}
                >
                  {platform}
                </button>
              ))}
            </div>
          </header>

          <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6">
            {filteredPosts.length === 0 ? (
              <div className="col-span-full py-12 text-center text-gray-400 italic bg-gray-50 rounded-xl border border-dashed border-gray-300">
                No posts found. Generate new ones!
              </div>
            ) : filteredPosts.map((post) => (
              <div
                key={post.id}
                className={cn(
                  "bg-white rounded-xl border shadow-sm overflow-hidden transition relative group",
                  post.status === "approved" ? "border-green-400 ring-1 ring-green-100" : "border-gray-200 hover:shadow-md"
                )}
              >
                {/* Visual Header */}
                <div className="h-40 bg-gray-100 flex items-center justify-center relative overflow-hidden">
                  {post.platform === "Instagram" ? (
                    <VideoPreview brandName={brandData?.brand_name || "Brand"} color="blue" />
                  ) : post.imageUrl ? (
                    <img src={post.imageUrl} alt="Generated" className="w-full h-full object-cover" />
                  ) : (
                    <div className="h-full w-full bg-gradient-to-br from-gray-200 to-gray-300 flex items-center justify-center text-gray-400">
                      <span className="text-sm font-medium">Image Generating...</span>
                    </div>
                  )}

                  <span className="absolute top-3 right-3 px-2 py-1 bg-white/90 backdrop-blur text-xs font-semibold rounded text-gray-700 shadow-sm z-20">
                    {post.platform === "Instagram" ? "Video Reel" : post.platform}
                  </span>
                  {post.status === "approved" && (
                    <div className="absolute inset-0 bg-green-500/10 flex items-center justify-center z-30">
                      <div className="bg-white text-green-700 px-3 py-1 rounded-full text-sm font-bold shadow-sm flex items-center gap-2">
                        <Check className="w-4 h-4" /> Approved
                      </div>
                    </div>
                  )}
                </div>

                {/* Content Body */}
                <div className="p-5">
                  <div className="mb-4">
                    {editingId === post.id ? (
                      <textarea
                        value={editContent}
                        onChange={(e) => setEditContent(e.target.value)}
                        className="w-full h-32 p-3 text-sm text-gray-700 border border-blue-300 rounded-lg focus:ring-2 focus:ring-blue-100 focus:border-blue-500 outline-none resize-none"
                      />
                    ) : (
                      <p className="text-sm text-gray-600 leading-relaxed whitespace-pre-wrap min-h-[5rem]">
                        {post.content}
                      </p>
                    )}
                  </div>

                  {/* Actions */}
                  <div className="flex items-center gap-2 pt-2 border-t border-gray-100">
                    {editingId === post.id ? (
                      <>
                        <button
                          onClick={handleSaveEdit}
                          className="flex-1 py-2 text-sm font-medium bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition flex justify-center items-center gap-2"
                        >
                          <Check className="w-4 h-4" /> Save
                        </button>
                        <button
                          onClick={handleCancelEdit}
                          className="flex-1 py-2 text-sm font-medium border border-gray-300 text-gray-600 rounded-lg hover:bg-gray-50 transition flex justify-center items-center gap-2"
                        >
                          <X className="w-4 h-4" /> Cancel
                        </button>
                      </>
                    ) : (
                      <>
                        {post.status !== "approved" && (
                          <button
                            onClick={() => handleStartEdit(post)}
                            className="p-2 text-gray-500 hover:bg-blue-50 hover:text-blue-600 rounded-lg transition"
                            title="Edit"
                          >
                            <Edit2 className="w-4 h-4" />
                          </button>
                        )}

                        <button
                          onClick={() => handleCopy(post.content)}
                          className="p-2 text-gray-500 hover:bg-gray-100 rounded-lg transition"
                          title="Copy to Clipboard"
                        >
                          <Copy className="w-4 h-4" />
                        </button>

                        <button
                          onClick={() => handleDelete(post.id)}
                          className="p-2 text-gray-500 hover:bg-red-50 hover:text-red-500 rounded-lg transition"
                          title="Delete"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>

                        {post.status !== "approved" && (
                          <button
                            onClick={() => handleApprove(post.id)}
                            className="ml-auto px-4 py-2 text-sm font-medium bg-slate-900 text-white rounded-lg hover:bg-slate-800 transition shadow-sm hover:shadow"
                          >
                            Approve
                          </button>
                        )}
                      </>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </main>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col justify-center items-center p-4 text-slate-900">
      <div className="max-w-xl w-full bg-white rounded-2xl shadow-xl p-8 sm:p-12 border border-blue-50">
        <div className="text-center mb-10">
          <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-blue-600 text-white mb-6 shadow-lg shadow-blue-200 transform rotate-3">
            <svg className="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
          </div>
          <h1 className="text-3xl font-extrabold text-slate-900 tracking-tight">AutoBrand AI</h1>
          <p className="text-slate-500 mt-3 text-lg">Enter your website URL to instantly unlock your brand persona and generated content.</p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <label htmlFor="url" className="sr-only">Website URL</label>
            <div className="relative">
              <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-gray-400">
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9" />
                </svg>
              </div>
              <input
                type="url"
                id="url"
                value={url}
                onChange={(e) => setUrl(e.target.value)}
                placeholder="https://example.com"
                required
                className="w-full pl-12 pr-4 py-4 rounded-xl border border-gray-200 bg-gray-50 text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition text-base"
              />
            </div>
          </div>

          {error && (
            <div className="p-4 bg-red-50 text-red-700 text-sm rounded-xl flex items-start gap-3 border border-red-100">
              <AlertCircle className="w-5 h-5 shrink-0 mt-0.5" />
              <span>{error}</span>
            </div>
          )}

          <button
            type="submit"
            disabled={isLoading}
            className="w-full py-4 px-6 bg-blue-600 hover:bg-blue-700 active:bg-blue-800 text-white font-bold rounded-xl shadow-lg shadow-blue-200 transition-all transform hover:-translate-y-0.5 disabled:opacity-70 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-3"
          >
            {isLoading ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                Analyzing Brand Identity...
              </>
            ) : (
              <>
                Generate Brand Strategy
                <ArrowRight className="w-5 h-5" />
              </>
            )}
          </button>
        </form>
        <div className="mt-8 text-center">
          <p className="text-xs text-slate-400">Supported: Landing pages, Corporate sites, E-commerce</p>
        </div>
      </div>
    </div>
  );
}
