'use client'

import { Button } from '@/components/ui/button'
import { useState, useRef } from 'react'
import Link from 'next/link'
import { useRouter } from 'next/navigation'
import { Upload, FileText, CheckCircle2, ArrowRight, Zap } from 'lucide-react'

export default function ResumeUploadPage() {
  const [file, setFile] = useState<File | null>(null)
  const [isDragging, setIsDragging] = useState(false)
  const [loading, setLoading] = useState(false)
  const [uploaded, setUploaded] = useState(false)
  const fileInputRef = useRef<HTMLInputElement>(null)
  const router = useRouter()

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault()
    setIsDragging(true)
  }

  const handleDragLeave = () => {
    setIsDragging(false)
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    setIsDragging(false)
    const droppedFiles = e.dataTransfer.files
    if (droppedFiles.length > 0) {
      setFile(droppedFiles[0])
    }
  }

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0])
    }
  }

  const handleUpload = async () => {
    if (!file) return
    setLoading(true)
    try {
      // Simulate upload
      await new Promise(resolve => setTimeout(resolve, 1500))
      setUploaded(true)
    } finally {
      setLoading(false)
    }
  }

  const handleContinue = () => {
    router.push('/onboarding/preferences')
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-background to-muted/20">
      {/* Navigation */}
      <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-50 bg-background/95">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2 group">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary to-accent flex items-center justify-center">
              <Zap className="w-5 h-5 text-primary-foreground" />
            </div>
            <span className="text-xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent group-hover:opacity-80 transition-opacity">
              OutreachAI
            </span>
          </Link>
        </div>
      </nav>

      {/* Content */}
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Progress indicator */}
        <div className="flex gap-4 mb-12">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-full bg-primary text-primary-foreground flex items-center justify-center text-sm font-semibold">
              1
            </div>
            <span className="text-sm font-medium text-foreground">Resume</span>
          </div>
          <div className="flex-1 h-1 bg-border rounded-full mt-4" />
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-full bg-muted text-muted-foreground flex items-center justify-center text-sm font-semibold">
              2
            </div>
            <span className="text-sm font-medium text-muted-foreground">Preferences</span>
          </div>
        </div>

        {/* Main content */}
        <div className="max-w-2xl">
          <div className="space-y-8">
            <div className="space-y-2">
              <h1 className="text-4xl font-bold text-foreground">Upload Your Resume</h1>
              <p className="text-lg text-muted-foreground">
                Share your resume so we can better understand your background and find the right opportunities
              </p>
            </div>

            {!uploaded ? (
              <div className="space-y-6">
                <div
                  onDragOver={handleDragOver}
                  onDragLeave={handleDragLeave}
                  onDrop={handleDrop}
                  onClick={() => fileInputRef.current?.click()}
                  className={`group relative p-12 rounded-2xl border-2 border-dashed cursor-pointer transition-all duration-300 ${
                    isDragging
                      ? 'border-primary bg-primary/5'
                      : file
                        ? 'border-primary/50 bg-primary/5'
                        : 'border-border/50 hover:border-primary/50 hover:bg-card/50'
                  }`}
                >
                  <input
                    ref={fileInputRef}
                    type="file"
                    onChange={handleFileSelect}
                    accept=".pdf,.doc,.docx"
                    className="hidden"
                  />

                  <div className="flex flex-col items-center justify-center space-y-4 text-center">
                    {file ? (
                      <>
                        <div className="w-16 h-16 rounded-xl bg-primary/10 flex items-center justify-center">
                          <FileText className="w-8 h-8 text-primary" />
                        </div>
                        <div>
                          <p className="font-semibold text-foreground">{file.name}</p>
                          <p className="text-sm text-muted-foreground">{(file.size / 1024).toFixed(2)} KB</p>
                        </div>
                      </>
                    ) : (
                      <>
                        <div className="w-16 h-16 rounded-xl bg-gradient-to-br from-primary/20 to-accent/20 flex items-center justify-center group-hover:from-primary/30 group-hover:to-accent/30 transition-colors">
                          <Upload className="w-8 h-8 text-primary" />
                        </div>
                        <div>
                          <p className="font-semibold text-foreground">Drag and drop your resume</p>
                          <p className="text-sm text-muted-foreground">or click to browse</p>
                        </div>
                      </>
                    )}
                  </div>
                </div>

                <div className="flex gap-3">
                  <Button
                    onClick={handleUpload}
                    disabled={!file || loading}
                    className="flex-1 h-12 bg-primary hover:bg-primary/90 text-primary-foreground font-medium"
                  >
                    {loading ? 'Uploading...' : 'Upload Resume'}
                  </Button>
                  <Button
                    variant="outline"
                    className="px-6 h-12"
                    onClick={() => setFile(null)}
                  >
                    Clear
                  </Button>
                </div>

                <p className="text-sm text-muted-foreground text-center">
                  Supported formats: PDF, DOC, DOCX (Max 10 MB)
                </p>
              </div>
            ) : (
              <div className="space-y-6">
                <div className="p-6 rounded-2xl border border-primary/20 bg-primary/5 space-y-4">
                  <div className="flex items-start gap-4">
                    <div className="w-12 h-12 rounded-lg bg-green-500/20 flex items-center justify-center flex-shrink-0">
                      <CheckCircle2 className="w-6 h-6 text-green-600" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-foreground mb-1">Resume Uploaded Successfully</h3>
                      <p className="text-sm text-muted-foreground">
                        {file?.name} has been uploaded and is ready for analysis
                      </p>
                    </div>
                  </div>
                </div>

                <div className="p-6 rounded-xl border border-border/50 bg-card/50 space-y-4">
                  <h3 className="font-semibold text-foreground">What happens next?</h3>
                  <ul className="space-y-3">
                    <li className="flex gap-3 text-sm">
                      <span className="text-primary font-bold">✓</span>
                      <span>Our AI analyzes your resume and experience</span>
                    </li>
                    <li className="flex gap-3 text-sm">
                      <span className="text-primary font-bold">✓</span>
                      <span>We'll ask about your preferences in the next step</span>
                    </li>
                    <li className="flex gap-3 text-sm">
                      <span className="text-primary font-bold">✓</span>
                      <span>Get matched with perfect opportunities</span>
                    </li>
                  </ul>
                </div>

                <Button
                  onClick={handleContinue}
                  className="w-full h-12 bg-primary hover:bg-primary/90 text-primary-foreground font-medium gap-2"
                >
                  Continue to Preferences <ArrowRight className="w-4 h-4" />
                </Button>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
