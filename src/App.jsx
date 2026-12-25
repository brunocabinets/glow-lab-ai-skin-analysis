import { useState } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { Camera, Sparkles, TrendingUp, User, ShoppingBag, Star, Heart } from 'lucide-react'
import { motion } from 'framer-motion'
import './App.css'

function App() {
  const [currentView, setCurrentView] = useState('dashboard')
  const [analysisProgress, setAnalysisProgress] = useState(0)
  const [isAnalyzing, setIsAnalyzing] = useState(false)

  const koreanProducts = [
    {
      name: "AXIS-Y Dark Spot Correcting Glow Serum",
      brand: "AXIS-Y",
      ingredients: "5% Niacinamide, Squalane",
      price: "$18.50",
      rating: 4.8,
      concerns: ["Dark Spots", "Hyperpigmentation"]
    },
    {
      name: "Goodal Green Tangerine Vita C Dark Spot Serum",
      brand: "Goodal",
      ingredients: "70% Green Tangerine Extract, Vitamin C",
      price: "$22.00",
      rating: 4.9,
      concerns: ["Vitamin C", "Brightening"]
    },
    {
      name: "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule",
      brand: "SKIN1004",
      ingredients: "Centella Asiatica, Niacinamide, Madecassoside",
      price: "$16.80",
      rating: 4.7,
      concerns: ["Soothing", "Brightening"]
    }
  ]

  const simulateAnalysis = () => {
    setIsAnalyzing(true)
    setAnalysisProgress(0)
    
    const interval = setInterval(() => {
      setAnalysisProgress(prev => {
        if (prev >= 100) {
          clearInterval(interval)
          setIsAnalyzing(false)
          setCurrentView('results')
          return 100
        }
        return prev + 10
      })
    }, 200)
  }

  const DashboardView = () => (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-6"
    >
      <div className="text-center space-y-4">
        <motion.div
          initial={{ scale: 0.8 }}
          animate={{ scale: 1 }}
          transition={{ delay: 0.2 }}
        >
          <h1 className="text-4xl font-bold bg-gradient-to-r from-pink-500 to-purple-600 bg-clip-text text-transparent">
            GLOW LAB
          </h1>
          <p className="text-lg text-muted-foreground">Korean Skincare AI Analysis</p>
        </motion.div>
        
        <Card className="bg-gradient-to-br from-pink-50 to-purple-50 border-pink-200">
          <CardContent className="p-6">
            <div className="flex items-center space-x-3">
              <Sparkles className="h-8 w-8 text-pink-500" />
              <div className="text-left">
                <h3 className="font-semibold">Welcome back, Sarah!</h3>
                <p className="text-sm text-muted-foreground">Ready for your skin analysis?</p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-2 gap-4">
        <motion.div whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}>
          <Card className="cursor-pointer hover:shadow-lg transition-all duration-300" onClick={() => setCurrentView('camera')}>
            <CardContent className="p-6 text-center space-y-3">
              <div className="mx-auto w-12 h-12 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-full flex items-center justify-center">
                <Camera className="h-6 w-6 text-white" />
              </div>
              <div>
                <h3 className="font-semibold">Analyze Skin</h3>
                <p className="text-sm text-muted-foreground">AI-powered analysis</p>
              </div>
            </CardContent>
          </Card>
        </motion.div>

        <motion.div whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}>
          <Card className="cursor-pointer hover:shadow-lg transition-all duration-300" onClick={() => setCurrentView('products')}>
            <CardContent className="p-6 text-center space-y-3">
              <div className="mx-auto w-12 h-12 bg-gradient-to-br from-pink-500 to-rose-500 rounded-full flex items-center justify-center">
                <ShoppingBag className="h-6 w-6 text-white" />
              </div>
              <div>
                <h3 className="font-semibold">K-Beauty Products</h3>
                <p className="text-sm text-muted-foreground">Curated recommendations</p>
              </div>
            </CardContent>
          </Card>
        </motion.div>

        <motion.div whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}>
          <Card className="cursor-pointer hover:shadow-lg transition-all duration-300" onClick={() => setCurrentView('progress')}>
            <CardContent className="p-6 text-center space-y-3">
              <div className="mx-auto w-12 h-12 bg-gradient-to-br from-green-500 to-emerald-500 rounded-full flex items-center justify-center">
                <TrendingUp className="h-6 w-6 text-white" />
              </div>
              <div>
                <h3 className="font-semibold">Progress Tracking</h3>
                <p className="text-sm text-muted-foreground">See your improvement</p>
              </div>
            </CardContent>
          </Card>
        </motion.div>

        <motion.div whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}>
          <Card className="cursor-pointer hover:shadow-lg transition-all duration-300" onClick={() => setCurrentView('profile')}>
            <CardContent className="p-6 text-center space-y-3">
              <div className="mx-auto w-12 h-12 bg-gradient-to-br from-purple-500 to-indigo-500 rounded-full flex items-center justify-center">
                <User className="h-6 w-6 text-white" />
              </div>
              <div>
                <h3 className="font-semibold">Profile</h3>
                <p className="text-sm text-muted-foreground">Settings & preferences</p>
              </div>
            </CardContent>
          </Card>
        </motion.div>
      </div>
    </motion.div>
  )

  const CameraView = () => (
    <motion.div 
      initial={{ opacity: 0, x: 20 }}
      animate={{ opacity: 1, x: 0 }}
      className="space-y-6"
    >
      <div className="flex items-center space-x-3">
        <Button variant="ghost" onClick={() => setCurrentView('dashboard')}>
          ←
        </Button>
        <h2 className="text-2xl font-bold">Skin Analysis</h2>
      </div>

      <Card>
        <CardContent className="p-6">
          <div className="aspect-square bg-gradient-to-br from-gray-100 to-gray-200 rounded-lg flex items-center justify-center mb-6">
            <div className="text-center space-y-4">
              <Camera className="h-16 w-16 text-gray-400 mx-auto" />
              <p className="text-gray-600">Position your face in the frame</p>
              <div className="w-48 h-48 border-2 border-dashed border-pink-300 rounded-full mx-auto flex items-center justify-center">
                <span className="text-pink-400 text-sm">Face outline</span>
              </div>
            </div>
          </div>

          {isAnalyzing ? (
            <div className="space-y-4">
              <div className="text-center">
                <p className="font-semibold">Analyzing your skin...</p>
                <p className="text-sm text-muted-foreground">Using AI to detect dark spots and skin concerns</p>
              </div>
              <Progress value={analysisProgress} className="w-full" />
              <p className="text-center text-sm">{analysisProgress}% complete</p>
            </div>
          ) : (
            <Button 
              onClick={simulateAnalysis}
              className="w-full bg-gradient-to-r from-pink-500 to-purple-600 hover:from-pink-600 hover:to-purple-700"
              size="lg"
            >
              <Camera className="mr-2 h-5 w-5" />
              Capture & Analyze
            </Button>
          )}
        </CardContent>
      </Card>
    </motion.div>
  )

  const ResultsView = () => (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-6"
    >
      <div className="flex items-center space-x-3">
        <Button variant="ghost" onClick={() => setCurrentView('dashboard')}>
          ←
        </Button>
        <h2 className="text-2xl font-bold">Analysis Results</h2>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Sparkles className="h-5 w-5 text-pink-500" />
            <span>Skin Analysis Complete</span>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="aspect-square bg-gradient-to-br from-gray-100 to-gray-200 rounded-lg flex items-center justify-center relative">
            <div className="text-center">
              <User className="h-24 w-24 text-gray-400 mx-auto" />
              <div className="absolute top-8 left-16 w-3 h-3 bg-red-400 rounded-full opacity-70"></div>
              <div className="absolute top-16 left-24 w-2 h-2 bg-red-400 rounded-full opacity-70"></div>
              <div className="absolute top-12 right-20 w-2 h-2 bg-red-400 rounded-full opacity-70"></div>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="text-center p-4 bg-red-50 rounded-lg">
              <h4 className="font-semibold text-red-700">Dark Spots</h4>
              <p className="text-2xl font-bold text-red-600">3</p>
              <p className="text-sm text-red-600">Detected</p>
            </div>
            <div className="text-center p-4 bg-orange-50 rounded-lg">
              <h4 className="font-semibold text-orange-700">Severity</h4>
              <p className="text-lg font-bold text-orange-600">Moderate</p>
              <Badge variant="secondary" className="mt-1">Treatable</Badge>
            </div>
          </div>

          <Button 
            onClick={() => setCurrentView('products')}
            className="w-full bg-gradient-to-r from-pink-500 to-purple-600"
          >
            View Recommended Products
          </Button>
        </CardContent>
      </Card>
    </motion.div>
  )

  const ProductsView = () => (
    <motion.div 
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      className="space-y-6"
    >
      <div className="flex items-center space-x-3">
        <Button variant="ghost" onClick={() => setCurrentView('dashboard')}>
          ←
        </Button>
        <h2 className="text-2xl font-bold">K-Beauty Recommendations</h2>
      </div>

      <div className="space-y-4">
        {koreanProducts.map((product, index) => (
          <motion.div
            key={index}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <Card className="hover:shadow-lg transition-all duration-300">
              <CardContent className="p-6">
                <div className="flex justify-between items-start mb-3">
                  <div className="flex-1">
                    <h3 className="font-semibold text-lg">{product.name}</h3>
                    <p className="text-sm text-muted-foreground mb-2">{product.brand}</p>
                    <p className="text-sm text-gray-600 mb-3">{product.ingredients}</p>
                  </div>
                  <div className="text-right">
                    <p className="font-bold text-lg text-pink-600">{product.price}</p>
                    <div className="flex items-center space-x-1">
                      <Star className="h-4 w-4 fill-yellow-400 text-yellow-400" />
                      <span className="text-sm">{product.rating}</span>
                    </div>
                  </div>
                </div>
                
                <div className="flex flex-wrap gap-2 mb-4">
                  {product.concerns.map((concern, i) => (
                    <Badge key={i} variant="secondary" className="bg-pink-100 text-pink-700">
                      {concern}
                    </Badge>
                  ))}
                </div>

                <div className="flex space-x-2">
                  <Button className="flex-1 bg-gradient-to-r from-pink-500 to-purple-600">
                    Add to Cart
                  </Button>
                  <Button variant="outline" size="icon">
                    <Heart className="h-4 w-4" />
                  </Button>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>
    </motion.div>
  )

  const ProgressView = () => (
    <motion.div 
      initial={{ opacity: 0, x: 20 }}
      animate={{ opacity: 1, x: 0 }}
      className="space-y-6"
    >
      <div className="flex items-center space-x-3">
        <Button variant="ghost" onClick={() => setCurrentView('dashboard')}>
          ←
        </Button>
        <h2 className="text-2xl font-bold">Progress Tracking</h2>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Your Skin Journey</CardTitle>
          <CardDescription>Track your improvement over time</CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className="grid grid-cols-3 gap-4 text-center">
            <div className="p-4 bg-green-50 rounded-lg">
              <h4 className="font-semibold text-green-700">Week 1</h4>
              <p className="text-2xl font-bold text-green-600">5</p>
              <p className="text-sm text-green-600">Dark spots</p>
            </div>
            <div className="p-4 bg-yellow-50 rounded-lg">
              <h4 className="font-semibold text-yellow-700">Week 4</h4>
              <p className="text-2xl font-bold text-yellow-600">3</p>
              <p className="text-sm text-yellow-600">Dark spots</p>
            </div>
            <div className="p-4 bg-blue-50 rounded-lg">
              <h4 className="font-semibold text-blue-700">Today</h4>
              <p className="text-2xl font-bold text-blue-600">2</p>
              <p className="text-sm text-blue-600">Dark spots</p>
            </div>
          </div>

          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm font-medium">Overall Improvement</span>
              <span className="text-sm text-green-600 font-semibold">60% better</span>
            </div>
            <Progress value={60} className="w-full" />
          </div>

          <div className="p-4 bg-gradient-to-r from-green-50 to-blue-50 rounded-lg">
            <h4 className="font-semibold text-green-700 mb-2">🎉 Great Progress!</h4>
            <p className="text-sm text-gray-600">
              You've reduced dark spots by 60% in 4 weeks. Keep using your recommended products for continued improvement.
            </p>
          </div>
        </CardContent>
      </Card>
    </motion.div>
  )

  const ProfileView = () => (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-6"
    >
      <div className="flex items-center space-x-3">
        <Button variant="ghost" onClick={() => setCurrentView('dashboard')}>
          ←
        </Button>
        <h2 className="text-2xl font-bold">Profile</h2>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Sarah Kim</CardTitle>
          <CardDescription>GLOW LAB Member since March 2024</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="text-sm font-medium">Skin Type</label>
              <p className="text-lg">Combination</p>
            </div>
            <div>
              <label className="text-sm font-medium">Primary Concern</label>
              <p className="text-lg">Dark Spots</p>
            </div>
            <div>
              <label className="text-sm font-medium">Age Range</label>
              <p className="text-lg">25-30</p>
            </div>
            <div>
              <label className="text-sm font-medium">Skin Sensitivity</label>
              <p className="text-lg">Normal</p>
            </div>
          </div>

          <div className="pt-4 border-t">
            <h4 className="font-semibold mb-3">Analysis History</h4>
            <div className="space-y-2">
              <div className="flex justify-between items-center p-3 bg-gray-50 rounded-lg">
                <span className="text-sm">Latest Analysis</span>
                <span className="text-sm text-muted-foreground">Today</span>
              </div>
              <div className="flex justify-between items-center p-3 bg-gray-50 rounded-lg">
                <span className="text-sm">Previous Analysis</span>
                <span className="text-sm text-muted-foreground">1 week ago</span>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </motion.div>
  )

  const renderCurrentView = () => {
    switch (currentView) {
      case 'camera':
        return <CameraView />
      case 'results':
        return <ResultsView />
      case 'products':
        return <ProductsView />
      case 'progress':
        return <ProgressView />
      case 'profile':
        return <ProfileView />
      default:
        return <DashboardView />
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-pink-50 via-white to-purple-50">
      {/* Keep content clear of the iPhone notch and home indicator */}
      <div
        className="max-w-md mx-auto"
        style={{
          paddingTop: 'calc(1rem + env(safe-area-inset-top))',
          paddingRight: 'calc(1rem + env(safe-area-inset-right))',
          paddingBottom: 'calc(1rem + env(safe-area-inset-bottom))',
          paddingLeft: 'calc(1rem + env(safe-area-inset-left))',
        }}
      >
        {renderCurrentView()}
      </div>
    </div>
  )
}

export default App
