import { Upload, Zap, Eye, Settings, Package, FileText, PenTool, Image } from 'lucide-react';
import { Link } from 'react-router';

export function LandingPage() {
  return (
    <div className="min-h-screen bg-[#F8FAFC]">
      {/* Header */}
      <header className="border-b border-gray-200 bg-white">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-[#2F7AED] flex items-center justify-center">
              <Package className="w-5 h-5 text-white" />
            </div>
            <span className="text-xl font-semibold text-[#1F2937]">VectorTrace</span>
          </div>
          <Link to="/converter">
            <button className="px-4 py-2 rounded-lg bg-[#2F7AED] text-white hover:bg-[#2563D4] transition-colors">
              Open Tool
            </button>
          </Link>
        </div>
      </header>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-6 pt-20 pb-16 text-center">
        <h1 className="text-5xl font-bold text-[#1F2937] mb-4">
          Convert Images to Clean SVGs in Seconds
        </h1>
        <p className="text-xl text-[#6B7280] mb-12 max-w-2xl mx-auto">
          Best for logos, icons, signatures & line art
        </p>

        {/* CTA Button */}
        <Link to="/converter">
          <button className="px-8 py-4 rounded-xl bg-[#2F7AED] text-white font-medium hover:bg-[#2563D4] transition-all hover:shadow-lg flex items-center gap-2 mx-auto mb-16">
            <Upload className="w-5 h-5" />
            Upload Image
          </button>
        </Link>

        {/* Drag & Drop Upload Box */}
        <Link to="/converter">
          <div className="max-w-2xl mx-auto border-2 border-dashed border-[#2F7AED] rounded-2xl p-16 bg-white hover:bg-[#F0F7FF] transition-colors cursor-pointer group">
            <div className="flex flex-col items-center">
              <div className="w-16 h-16 rounded-full bg-[#E0EFFE] flex items-center justify-center mb-4 group-hover:scale-110 transition-transform">
                <Upload className="w-8 h-8 text-[#2F7AED]" />
              </div>
              <p className="text-lg text-[#1F2937] mb-2">Drag & drop your image here</p>
              <p className="text-sm text-[#6B7280]">or click to upload</p>
              <p className="text-xs text-[#6B7280] mt-4">Supports PNG, JPG</p>
            </div>
          </div>
        </Link>
      </section>

      {/* Features Section */}
      <section className="max-w-7xl mx-auto px-6 py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="bg-white rounded-xl p-8 shadow-sm border border-gray-100">
            <div className="w-12 h-12 rounded-lg bg-[#E0EFFE] flex items-center justify-center mb-4">
              <Zap className="w-6 h-6 text-[#2F7AED]" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937] mb-2">
              High-quality vector tracing
            </h3>
            <p className="text-sm text-[#6B7280]">
              Get crisp, scalable vectors from your raster images
            </p>
          </div>

          <div className="bg-white rounded-xl p-8 shadow-sm border border-gray-100">
            <div className="w-12 h-12 rounded-lg bg-[#E0EFFE] flex items-center justify-center mb-4">
              <Eye className="w-6 h-6 text-[#2F7AED]" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937] mb-2">
              Instant preview
            </h3>
            <p className="text-sm text-[#6B7280]">
              See results in real-time as you adjust settings
            </p>
          </div>

          <div className="bg-white rounded-xl p-8 shadow-sm border border-gray-100">
            <div className="w-12 h-12 rounded-lg bg-[#E7FDE5] flex items-center justify-center mb-4">
              <FileText className="w-6 h-6 text-[#71E360]" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937] mb-2">
              Download clean SVG
            </h3>
            <p className="text-sm text-[#6B7280]">
              Export optimized SVG files ready to use
            </p>
          </div>

          <div className="bg-white rounded-xl p-8 shadow-sm border border-gray-100">
            <div className="w-12 h-12 rounded-lg bg-[#E0EFFE] flex items-center justify-center mb-4">
              <Settings className="w-6 h-6 text-[#2F7AED]" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937] mb-2">
              Adjust controls for better output
            </h3>
            <p className="text-sm text-[#6B7280]">
              Fine-tune threshold, smoothness, and more
            </p>
          </div>
        </div>
      </section>

      {/* Supported Use Cases */}
      <section className="max-w-7xl mx-auto px-6 py-16">
        <h2 className="text-3xl font-bold text-[#1F2937] text-center mb-12">
          Perfect for
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          <div className="text-center">
            <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-[#2F7AED] to-[#1E5FBD] flex items-center justify-center mx-auto mb-4">
              <Package className="w-10 h-10 text-white" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937]">Logos</h3>
            <p className="text-sm text-[#6B7280] mt-2">
              Convert your logo to scalable vector format
            </p>
          </div>

          <div className="text-center">
            <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-[#71E360] to-[#4EBE3D] flex items-center justify-center mx-auto mb-4">
              <Settings className="w-10 h-10 text-white" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937]">Icons</h3>
            <p className="text-sm text-[#6B7280] mt-2">
              Transform icons into vector graphics
            </p>
          </div>

          <div className="text-center">
            <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-[#2F7AED] to-[#1E5FBD] flex items-center justify-center mx-auto mb-4">
              <PenTool className="w-10 h-10 text-white" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937]">Signatures</h3>
            <p className="text-sm text-[#6B7280] mt-2">
              Digitize handwritten signatures
            </p>
          </div>

          <div className="text-center">
            <div className="w-20 h-20 rounded-2xl bg-gradient-to-br from-[#71E360] to-[#4EBE3D] flex items-center justify-center mx-auto mb-4">
              <Image className="w-10 h-10 text-white" />
            </div>
            <h3 className="text-lg font-semibold text-[#1F2937]">Line drawings</h3>
            <p className="text-sm text-[#6B7280] mt-2">
              Convert sketches to clean vectors
            </p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-gray-200 bg-white mt-20">
        <div className="max-w-7xl mx-auto px-6 py-8">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 rounded-lg bg-[#2F7AED] flex items-center justify-center">
                <Package className="w-4 h-4 text-white" />
              </div>
              <span className="text-sm text-[#6B7280]">© 2026 VectorTrace</span>
            </div>
            <div className="flex gap-6">
              <a href="#" className="text-sm text-[#6B7280] hover:text-[#2F7AED] transition-colors">
                Privacy
              </a>
              <a href="#" className="text-sm text-[#6B7280] hover:text-[#2F7AED] transition-colors">
                Terms
              </a>
              <a href="#" className="text-sm text-[#6B7280] hover:text-[#2F7AED] transition-colors">
                Contact
              </a>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}
